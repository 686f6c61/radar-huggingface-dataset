# ponzles/Qwen4-35B-A3B-DFlash2-Q4_K_M-MIX-GGUF

## Resumen

Qwen4-35B-A3B-DFlash2-Q4_K_M-MIX-GGUF es una cuantizacion GGUF en Q4_K_M del modelo RadixArk/Qwen4-35B-A3B-Dflash2, publicada por el usuario ponzles. Se trata de un modelo borrador (draft model) disenado para decodificacion especulativa, es decir, para acelerar la inferencia de un modelo objetivo mayor prediciendo varios tokens por paso que luego se validan en paralelo. El prefijo "A3B" indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 3 mil millones de parametros activos por token, mientras que el nombre comercial sugiere un total de 35 mil millones.

La relevancia de esta publicacion radica en que empaqueta un draft model en formato GGUF cuantizado a 4 bits, lo que permite integrarlo en llama.cpp y LM Studio para acelerar la generacion de texto en hardware de consumo, sin necesidad de GPU de datacenter. El repositorio ocupa 1,7 GB y acumula 3520 descargas, lo que indica interes practico en la comunidad de inferencia local.

No obstante, existe una discrepancia notable entre el nombre del modelo (35B) y el recuento real de parametros en safetensors del repositorio base reportado por Hugging Face (395.158.784, es decir, unos 0,4 mil millones). Esta ficha documenta ambos datos y advierte sobre la inconsistencia, ya que condiciona cualquier estimacion de rendimiento o de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) segun nomenclatura A3B; detalles de capas y atencion no disponibles |
| Parametros totales | 35B segun nombre comercial; 395.158.784 segun safetensors del modelo base (dato en conflicto) |
| Parametros activos | ~3B (indicado por el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base RadixArk/Qwen4-35B-A3B-Dflash2 emplea una arquitectura transformer con mezcla de expertos, a juzgar por la convencion de nombres "A3B" (3B activos) y el total declarado de 35B. El sufijo "DFlash2" y las etiquetas del repositorio (speculative-decoding, draft-model) indican que se trata de un modelo borrador optimizado para decodificacion especulativa, probablemente entrenado para alinear sus predicciones con las de un modelo objetivo Qwen4 mayor. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal es su rol como draft model dentro de un esquema de decodificacion especulativa: genera candidatos de varios tokens que el modelo verificador valida en una sola pasada, reduciendo el coste por token generado. La cuantizacion Q4_K_M reduce el peso a aproximadamente 4,5 bits por parametro, lo que facilita su despliegue en llama.cpp y LM Studio. No se documentan detalles sobre atencion lineal, decodificacion especulativa interna ni otras optimizaciones arquitectonicas del modelo base.

## Capacidades

- Generacion de texto conversacional, segun el pipeline text-generation y la etiqueta conversational.
- Funcion como modelo borrador para decodificacion especulativa, acelerando la inferencia de un modelo objetivo compatible.
- Integracion con llama.cpp y LM Studio mediante formato GGUF.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Aceleracion de inferencia local: usar este draft model junto a un Qwen4 mayor en llama.cpp para reducir la latencia por token mediante decodificacion especulativa, aprovechando su tamano reducido en Q4_K_M.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 1,7 GB, cabe en tarjetas con 8 GB o menos de VRAM y deja espacio para el modelo verificador.
- Prototipado rapido en LM Studio: cargar el GGUF directamente para experimentar con decodificacion especulativa sin configurar infraestructura de servidor.
- Evaluacion de pipelines de generacion de texto: emplearlo como borrador en pruebas A/B para medir la ganancia de throughput frente a generacion autoregresiva estandar.
- Investigacion sobre decodificacion especulativa: servir como banco de pruebas para estudiar la tasa de aceptacion de tokens candidatos en distintos dominios.
- Integracion en aplicaciones de chat de baja latencia: combinado con un modelo verificador, reducir el tiempo hasta el primer token percibido en asistentes conversacionales desplegados en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB para los pesos en Q4_K_M, mas overhead de contexto y del modelo verificador si se usa en decodificacion especulativa.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el draft model aislado; para el par completo (draft + verificador) se requiere capacidad suficiente para ambos.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060, RTX 4090 y similares, siempre que el verificador quepa en la VRAM restante.
- Opciones de despliegue: llama.cpp, LM Studio, y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles; dependen del modelo verificador y de la tasa de aceptacion de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ponzles/Qwen4-35B-A3B-DFlash2-Q4_K_M-MIX-GGUF | 35B declarados / 0,4B en safetensors | no disponible | GGUF Q4_K_M | Apache 2.0 | Draft model cuantizado |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B declarados / 0,4B en safetensors | no disponible | safetensors | Apache 2.0 | Modelo base sin cuantizar |
| Otros draft models GGUF para decodificacion especulativa | no disponible | no disponible | GGUF | variable | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- Discrepancia critica de parametros: el nombre indica 35B pero el recuento en safetensors del modelo base es de 395 millones; verificar antes de planificar hardware.
- Al ser un draft model, su utilidad esta ligada a un modelo verificador compatible; no esta pensado para generacion autonoma de alta calidad.
- No se declaran idiomas soportados, lo que impide garantizar cobertura multilingue.
- Riesgo de alucinacion inherente a los modelos generativos; la decodificacion especulativa no lo elimina, solo acelera.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del verificador utilizado.
- La cuantizacion Q4_K_M introduce perdida de precision frente al modelo base en safetensors.
- No se documentan requisitos de contexto ni limites de longitud de secuencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ponzles/Qwen4-35B-A3B-DFlash2-Q4_K_M-MIX-GGUF
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
