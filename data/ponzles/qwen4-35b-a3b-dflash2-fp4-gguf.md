# ponzles/Qwen4-35B-A3B-DFlash2-FP4-GGUF

## Resumen

Qwen4-35B-A3B-DFlash2-FP4-GGUF es una cuantizacion en formato GGUF, publicada por el usuario ponzles, del modelo RadixArk/Qwen4-35B-A3B-Dflash2. Se trata de un modelo derivado de la familia Qwen4 con arquitectura de mezcla de expertos (MoE), cuyo nombre indica 35 000 millones de parametros totales y aproximadamente 3000 millones de parametros activos por token. La variante "DFlash2" hace referencia a un modelo borrador (draft model) orientado a decodificacion especulativa, y esta publicacion concreta aplica cuantizacion FP4 para reducir el peso del repositorio a 1,7 GB.

El proposito principal de este artefacto es servir como modelo auxiliar de decodificacion especulativa dentro de pipelines de llama.cpp o LM Studio, acelerando la generacion del modelo objetivo al proponer tokens que luego se verifican. La cuantizacion FP4 y el formato GGUF lo hacen desplegable en hardware modesto, lo que resulta relevante para desarrolladores que quieren incorporar aceleracion por draft model sin disponer de GPUs de datacenter.

Conviene senalar que la informacion publicada es escasa: no hay model card tecnica sustantiva (el README contiene principalmente estilos CSS), no se declaran idiomas soportados y no se aportan resultados de benchmarks. Los datos de parametros totales registrados en safetensors (395 millones) no concuerdan con el nombre del modelo (35B-A3B), lo que sugiere que el repositorio podria contener unicamente un subconjunto de tensores o un modelo borrador de menor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun nomenclatura del modelo; detalles no disponibles |
| Parametros totales | 35 000 millones segun nombre; 395 158 784 segun safetensors (dato discrepante) |
| Parametros activos | Aproximadamente 3000 millones (segun sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP4 (cuantizacion de 4 bits en punto flotante), formato GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (destinado a llama.cpp y LM Studio) |

## Arquitectura y entrenamiento

El modelo base RadixArk/Qwen4-35B-A3B-Dflash2 pertenece a la familia Qwen4 y emplea una arquitectura de mezcla de expertos con aproximadamente 35 000 millones de parametros totales y unos 3000 millones activos por token. El sufijo "Dflash2" indica su funcion como modelo borrador para decodificacion especulativa, una tecnica en la que un modelo pequeno y rapido propone varios tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo el coste por token generado.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales mas alla de la propia decodificacion especulativa. La publicacion de ponzles se limita a aplicar cuantizacion FP4 sobre el modelo base y empaquetarlo en GGUF; no se documenta el proceso de cuantizacion ni las perdidas de calidad asociadas.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` y el pipeline `text-generation`.
- Funcion como modelo borrador en decodificacion especulativa, proponiendo tokens candidatos para acelerar un modelo objetivo mayor.
- Compatibilidad con llama.cpp y LM Studio, lo que permite integracion en flujos de inferencia locales.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su exposicion mediante APIs compatibles.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion publicada.
- Modo de razonamiento o thinking: no disponible.

## Casos de uso

- Aceleracion de inferencia local con decodificacion especulativa: el modelo actua como draft model que propone tokens rapidamente y un modelo objetivo mayor los verifica, reduciendo la latencia en entornos de escritorio con llama.cpp.
- Despliegue en LM Studio: al estar en formato GGUF y pesar 1,7 GB, puede cargarse en estaciones de trabajo con GPU de consumo para experimentar con decodificacion especulativa sin infraestructura dedicada.
- Prototipado de pipelines de generacion de texto: util para validar integraciones de API compatibles antes de escalar a modelos mayores.
- Investigacion sobre cuantizacion FP4: sirve como caso de estudio para medir el impacto de la cuantizacion de 4 bits en la calidad de las propuestas de un draft model.
- Pruebas de rendimiento comparativo: permite evaluar la ganancia de throughput de la decodificacion especulativa frente a la generacion autoregresiva estandar en hardware modesto.
- Entornos con memoria limitada: su tamano reducido permite mantenerlo cargado junto al modelo objetivo en GPUs con VRAM ajustada, algo inviable con draft models de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB para los pesos en FP4, mas overhead de contexto y runtime (estimacion no confirmada por el autor).
- GPU recomendadas: no disponible; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, aunque no hay confirmacion oficial.
- Opciones de despliegue: llama.cpp, LM Studio; compatible con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ponzles/Qwen4-35B-A3B-DFlash2-FP4-GGUF | 35B-A3B (nominal) / 395M (safetensors) | No disponible | Apache 2.0 | GGUF FP4 | Draft model cuantizado |
| RadixArk/Qwen4-35B-A3B-Dflash2 (modelo base) | 35B-A3B | No disponible | No disponible | No disponible | Origen de la cuantizacion |
| Otros draft models para decodificacion especulativa | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- La model card no contiene documentacion tecnica sustantiva (el README esta dominado por CSS), por lo que faltan datos esenciales de contexto, idiomas y entrenamiento.
- Existe una discrepancia entre los parametros del nombre (35B-A3B) y los registrados en safetensors (395 millones); conviene verificar el contenido real del repositorio antes de usarlo en produccion.
- Al ser una cuantizacion FP4, es esperable cierta perdida de calidad en las propuestas del draft model, aunque no se documenta su magnitud.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.
- Riesgo de alucinacion: no evaluado ni documentado.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base, no verificada en esta ficha.
- Como draft model, no esta pensado para generacion de texto de alta calidad por si mismo, sino para acelerar otro modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ponzles/Qwen4-35B-A3B-DFlash2-FP4-GGUF
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
