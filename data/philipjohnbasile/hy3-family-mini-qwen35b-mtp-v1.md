# philipjohnbasile/hy3-family-mini-qwen35b-mtp-v1

## Resumen

hy3-family-mini-qwen35b-mtp-v1 es un artefacto de cuantizacion y ablacion publicado por Wisp Science Lab (bajo la cuenta de Hugging Face philipjohnbasile), derivado del modelo Qwen/Qwen3.6-35B-A3B. Se trata de un modelo Mixture-of-Experts (MoE) de aproximadamente 34.660 millones de parametros totales, construido sobre el tronco de 4 bits de mlx-community y al que se le ha injertado la cabeza NextN/MTP (multi-token prediction) procedente de la version limpia de Qwen, con el objetivo de habilitar decodificacion autoespeculativa.

El modelo no es un entrenamiento original, sino un "graft" experimental: parte del tronco cuantizado a 4 bits con un ajuste LoRA filtrado por verificador (val 0.639, 8/10 en pruebas de estres) y anade la cabeza MTP para acelerar la generacion mediante prediccion de varios tokens por paso. Esta pensado para ejecutarse sobre Apple Silicon a traves de la libreria MLX, no para GPU CUDA.

Su relevancia es doble: por un lado demuestra tecnicas de injerto de cabezas especulativas sobre modelos MoE cuantizados; por otro, es un ejemplo de artefacto con estado de verificacion incompleto. La propia model card advierte de que la variante MTP esta "staged/recognized, not yet verified-runnable" y recomienda usar el hermano autorregresivo (AR sibling) como ruta de inferencia documentada. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con cabeza MTP/NextN injertada; tipo qwen3_5_mtp |
| Parametros totales | 34.660.608.768 (34,66 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (tronco mlx-community 4-bit); pesos en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE) del que se ha tomado el tronco cuantizado a 4 bits de mlx-community. Sobre ese tronco, Wisp Science Lab aplico un ajuste LoRA "verifier-filtered" (filtrado por verificador) y posteriormente injerto la cabeza MTP (mtp.*) procedente de mlx-community/Qwen3.6-35B-A3B-MTP-4bit. La cabeza MTP es un componente de borrador (draft) pensado para decodificacion autoespeculativa: el modelo predice varios tokens por paso y un verificador valida cuales se aceptan.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que el artefacto es un derivado de cuantizacion e injerto y no un entrenamiento desde cero. La innovacion tecnica destacable es precisamente el injerto de la cabeza MTP sobre un tronco MoE cuantizado, junto con el ajuste LoRA filtrado por verificador (con valor de validacion 0.639 y 8/10 en pruebas de estres ejecutadas). El autor indica que no se han fusionado adaptadores privados de dominio en esta build.

## Capacidades

- Generacion de texto y conversacion: el pipeline declarado es text-generation con soporte conversacional.
- Razonamiento y codigo: heredadas del modelo base Qwen3.6-35B-A3B (no verificadas de forma independiente en este artefacto).
- Decodificacion autoespeculativa: la cabeza MTP esta disenada para predecir multiples tokens y acelerar la inferencia, aunque la verificacion en runtime esta pendiente.
- Ejecucion en Apple Silicon: optimizado para MLX, lo que permite inferencia en hardware de Apple.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Tool calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre decodificacion especulativa: el artefacto sirve para estudiar el injerto de cabezas MTP sobre troncos MoE cuantizados y medir la tasa de aceptacion de tokens en MLX.
- Reproducibilidad de ablaciones: permite replicar el proceso de "graft" documentado en el repositorio hy3-demolition-mlx y comparar con el hermano AR.
- Prototipado local en Mac: al ejecutarse con MLX sobre Apple Silicon, es util para experimentar con un MoE de ~35B en equipos de escritorio Apple de gama alta.
- Evaluacion de cuantizacion 4-bit: sirve como banco de pruebas para medir la degradacion de calidad del tronco cuantizado frente al modelo original.
- Docencia y formacion: util para explicar en un entorno practico como funciona la prediccion multi-token y la verificacion de tokens aceptados.
- Base para experimentos de aceleracion: investigadores pueden partir de este checkpoint para validar backends como MTPLX 2.1.0 y medir latencia y throughput reales.
- No recomendado como base de produccion: dada la advertencia de verificacion pendiente, su uso en produccion deberia limitarse al hermano autorregresivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta el valor de validacion del ajuste LoRA (0.639) y un resultado de 8/10 en pruebas de estres ejecutadas, que no constituyen benchmarks comparables de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 21,7 GB y los tensores raiz suman 19,98 GB (18,61 GiB); se requiere memoria unificada suficiente para cargar el modelo completo (el autor advierte que el tamano de fichero no equivale al pico de RAM).
- Hardware objetivo: Apple Silicon (MLX); no esta pensado para GPU CUDA.
- GPU recomendadas: no disponible para CUDA; en Apple, equipos con memoria unificada amplia (Mac Studio o MacBook Pro de gama alta).
- Cabe en consumer GPU: no aplica en el sentido CUDA; en Apple Silicon requiere configuraciones de memoria unificada elevada.
- Opciones de despliegue: libreria MLX y backend MTPLX (version 2.1.0 segun el autor); no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; la aceleracion por MTP no esta verificada end-to-end en este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hy3-family-mini-qwen35b-mtp-v1 | 34,66 mil millones (MoE) | no disponible | Apache 2.0 | Artefacto MLX con MTP injertado; verificacion pendiente |
| hy3-family-mini-qwen35b-v1 (AR sibling) | ~34,66 mil millones (MoE) | no disponible | Apache 2.0 | Mismo tronco sin MTP; ruta de inferencia documentada |
| Qwen/Qwen3.6-35B-A3B (upstream) | ~35 mil millones (MoE) | no disponible | Apache 2.0 | Modelo base original de Qwen |
| mlx-community/Qwen3.6-35B-A3B-4bit | ~34,66 mil millones (MoE) | no disponible | Apache 2.0 | Tronco cuantizado 4-bit de referencia |

## Limitaciones y advertencias

- Verificacion en runtime pendiente: la cabeza MTP esta reconocida y cargada por el backend, pero no se ha demostrado la aceptacion de tokens ni la aceleracion real en este checkpoint.
- El fallo original de carga (`Model type qwen3_5_mtp not supported`) es historico; el autor confirma que MTPLX 2.1.0 incorpora soporte, pero no ha recalificado este artefacto end-to-end.
- Solo ingles: la etiqueta de idioma es unicamente "en", lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinacion: heredado del modelo base; no se han publicado evaluaciones de fidelidad en este derivado.
- Sesgos: no se documentan sesgos especificos en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se aplican los terminos del modelo upstream Qwen.
- Uso en produccion desaconsejado: el autor recomienda explicitamente el hermano autorregresivo como ruta documentada de inferencia.
- Estado de mantenimiento: el trabajo activo sobre este injerto MTP ha finalizado; el checkpoint queda disponible solo para investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/hy3-family-mini-qwen35b-mtp-v1
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Hermano autorregresivo (AR sibling): https://huggingface.co/philipjohnbasile/hy3-family-mini-qwen35b-v1
- Repositorio de scripts y recibos del injerto: https://github.com/PhilipJohnBasile/hy3-demolition-mlx
- Registro de release MTPLX 2.1.0: https://github.com/youssofal/MTPLX/pull/142
- Guia del modelo (Space): https://huggingface.co/spaces/philipjohnbasile/local-ai-guide
- Perfil del autor: https://huggingface.co/philipjohnbasile
- Wisp Science Lab: https://wisp.science/
- Registro de modelos de Wisp: https://wisp.science/models/
