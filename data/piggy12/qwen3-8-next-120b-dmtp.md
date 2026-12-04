# Piggy12/Qwen3.8-next-120b-dmtp

## Resumen

Qwen3.8-next-120b-dmtp es un modelo borrador (draft model) para decodificacion especulativa, no un modelo generativo autonomo. Lo publica el usuario Piggy12 en Hugging Face y esta disenado para acelerar la inferencia del modelo objetivo Qwen3.8 Next 120B combinando la prediccion nativa del primer token del modulo MTP (Multi-Token Prediction) con el borradorado paralelo por bloques de DFlash2. El resultado es un mecanismo denominado DMTP que propone varios tokens candidatos por ronda de verificacion, que el modelo objetivo valida despues.

El checkpoint contiene unicamente los pesos del borrador: 616.177.920 parametros en BF16 (aproximadamente 1,23 GB), con cinco capas, tamano oculto 2560 y tamano intermedio 7680. No incluye el modelo objetivo de 120B, su modulo MTP nativo ni el embedding de tokens y la cabeza de lenguaje compartidos, que deben aportarse por separado. Se trata de un ajuste fino continuado sobre el checkpoint publico Qwen3.8-Flash-Next-DFlash2, no de un entrenamiento desde cero.

Su relevancia es practica: la decodificacion especulativa es una de las tecnicas mas eficaces para reducir la latencia de generacion en modelos grandes, y este checkpoint eleva la tasa de aceptacion del primer token y la longitud aceptada por ronda frente a DFlash2 en todos los conjuntos evaluados. Requiere un runtime especifico (la rama sglang-dmtp), por lo que no es cargable con un Transformers estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador con backbone DFlash2 (5 capas), selector de candidatos de rango 256 y acondicionamiento residual T1 sobre MTP nativo |
| Parametros totales | 616.177.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 128K tokens de entrada y hasta 64K de salida en la evaluacion; el lanzador de referencia usa 64K |
| Tipos de cuantizacion | BF16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El borrador sigue el esquema DFlash2: cinco capas con tamano oculto 2560 e intermedio 7680, modulos de convolucion DFlash2 y un selector de candidatos de rango 256 con top-k 16. Toma caracteristicas del modelo objetivo de las capas 5, 15, 25, 35 y 45. La innovacion de DMTP es el acondicionamiento del primer token: el MTP nativo propone T1, y su embedding se combina con la representacion MTP que predijo T1 mediante una proyeccion residual normalizada, `E(T1) <- E(T1) + W [RMS(E(T1)); RMS(h_MTP)]`, aplicada solo al embedding de T1. Despues, DFlash2 borradoriza el resto de candidatos en paralelo sobre la secuencia `[A, T1, MASK x 6]` y el objetivo verifica el conjunto.

El entrenamiento es un ajuste fino continuado desde el checkpoint publico Qwen3.8-Flash-Next-DFlash2 (implementacion de Z Lab), con el modelo objetivo y el MTP nativo congelados. Se reporta el paso 7000 de fine-tuning, con los 84 tensores exportados, incluidos el selector y los pesos de acondicionamiento T1. Durante el entrenamiento T1 usa el token de referencia; en inferencia usa la propuesta del MTP. Los pesos estan en BF16.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3.8 Next 120B; no genera texto de forma autonoma.
- Prediccion del primer token apoyada en el modulo MTP nativo del objetivo.
- Borradorado paralelo por bloques de hasta siete propuestas por ronda de verificacion (ocho slots en el lanzador de referencia).
- Integracion con SGLang mediante la rama sglang-dmtp, con CUDA Graphs para objetivo y borrador.
- Soporte de contextos largos en la evaluacion: hasta 128K de entrada y 64K de salida.
- No dispone de tool calling, agentes, vision ni audio propios; esas capacidades dependen del modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegado junto a Qwen3.8 Next 120B en SGLang, reduce el numero de pasos de decodificacion al aceptar varios tokens por ronda, lo que baja la latencia por token generado.
- Agentes de codigo (SWE): en el conjunto SWE la longitud aceptada sube de 4,0989 a 4,4628 y la aceptacion del primer token del 81,96 % al 86,86 %, por lo que es adecuado para pipelines de generacion de parches y tareas de ingenieria de software.
- Razonamiento multi-paso: en el conjunto Reason la longitud aceptada pasa de 2,7902 a 3,2578, lo que resulta util en cadenas de razonamiento largas donde la latencia acumulada es critica.
- Agentes con tool calling: el conjunto Agent mejora de 3,8963 a 4,2819 de longitud aceptada, adecuado para bucles de agente con llamadas a herramientas y contexto largo.
- Tareas de horizonte largo: en Long-horizon la longitud aceptada sube de 3,5280 a 4,0195, util para sesiones prolongadas con contexto de hasta 64K tokens.
- Busqueda aumentada y recuperacion: en Search la aceptacion del primer token mejora del 63,23 % al 67,62 %, apropiado para pipelines RAG con generacion sobre documentos extensos.
- Servicio conversacional de alto volumen: con concurrencia de hasta 32 y TP4 en el lanzador de referencia, permite atender varias peticiones simultaneas reduciendo el coste por token verificado.

## Benchmarks y rendimiento

Evaluacion frente al checkpoint publico Qwen3.8-Flash-Next-DFlash2 sobre Qwen3.8 Next 120B, con rejection sampling a nivel de token, temperatura 1, batch 32, hasta 128K de entrada y 64K de salida. La longitud aceptada se mide por ronda de verificacion.

| Dataset | Longitud aceptada DFlash2 | Longitud aceptada DMTP | Aceptacion primer token DFlash2 | Aceptacion primer token DMTP |
|---|---:|---:|---:|---:|
| General | 2,5339 | 2,7944 | 61,80 % | 67,40 % |
| Reason | 2,7902 | 3,2578 | 69,46 % | 77,04 % |
| Agent | 3,8963 | 4,2819 | 76,82 % | 82,10 % |
| Long-horizon | 3,5280 | 4,0195 | 74,03 % | 81,43 % |
| SWE | 4,0989 | 4,4628 | 81,96 % | 86,86 % |
| Search | 2,9158 | 3,1454 | 63,23 % | 67,62 % |

No se publican resultados de MMLU, HumanEval ni GSM8K, ya que el borrador no se evalua como modelo generativo.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 1,23 GB en BF16; hay que sumar la del modelo objetivo Qwen3.8 Next 120B, su MTP nativo y el embedding y cabeza compartidos.
- El lanzador de referencia usa el objetivo sin cuantizar Qwen/Qwen3.8-Flash-Next con TP4, concurrencia hasta 32 y contexto de 64K; requiere una configuracion multi-GPU de clase centro de datos.
- No cabe en GPU de consumo por el tamano del objetivo; el borrador por si solo si cabria, pero es inutil sin el objetivo.
- Despliegue: exclusivamente mediante la rama sglang-dmtp de SGLang; no es compatible con Transformers estandar ni con un worker DFlash sin modificar.
- No se soportan objetivos en FP8 ni reutilizacion de prefix cache con este lanzador.
- Latencia y throughput: el autor indica que el rendimiento se sigue optimizando y que la aceleracion depende de la carga y del runtime; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3.8-next-120b-dmtp | 616 M (borrador) | 128K entrada / 64K salida en evaluacion | Apache 2.0 | MTP nativo + DFlash2 paralelo | Hugging Face, requiere runtime sglang-dmtp |
| Qwen3.8-Flash-Next-DFlash2 | no disponible | no disponible | no disponible | Borrador DFlash2 puro | Hugging Face (incoai) |
| DFlash2 (implementacion Z Lab) | no disponible | no disponible | no disponible | Borradorado paralelo DFlash2 | GitHub z-lab/dflash |

No se dispone de datos de otros borradores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce candidatos que el objetivo debe verificar; no puede usarse de forma autonoma.
- Requiere aportar por separado el objetivo Qwen3.8 Next 120B, su MTP nativo y el embedding y cabeza compartidos.
- Depende de un runtime especifico (rama sglang-dmtp); no carga con Transformers ni con workers DFlash sin modificar.
- El lanzador de referencia no soporta objetivos en FP8 ni prefix cache.
- El rendimiento esta en optimizacion: scheduling, gestion de cache y cobertura de CUDA Graphs requieren mejoras, y la aceleracion varia segun la carga.
- Al portar a otro framework hay que verificar alineacion de estados ocultos, acondicionamiento T1, estado HC/QSA y commit/rollback de la cache especulativa.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion propios; dependen del modelo objetivo.
- La licencia Apache 2.0 cubre los pesos del borrador; el codigo del runtime conserva su propia licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Piggy12/Qwen3.8-next-120b-dmtp
- Paper: https://arxiv.org/abs/2611.37561
- HF Paper: https://huggingface.co/papers/2611.37561
- Blog: https://sylvan820.github.io/D-MTP/
- GitHub (sglang-dmtp): https://github.com/Sylvan820/sglang-dmtp/tree/main
- PR de SGLang: https://github.com/sgl-project/sglang/pull/50270
- Checkpoint base DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Implementacion DFlash2 (Z Lab): https://github.com/z-lab/dflash
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
