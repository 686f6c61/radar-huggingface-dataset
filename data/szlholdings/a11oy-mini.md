# SZLHOLDINGS/A11OY-MINI

## Resumen

A11OY-MINI es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a generacion de texto. No es un modelo completo: el repositorio contiene un adaptador de rango bajo (r=16, alpha=32) aplicado a las proyecciones de atencion q/k/v/o, entrenado por su autor con 34 ejemplos (7 reservados para evaluacion) durante 300 pasos el 28 de noviembre de 2026.

El propio autor lo etiqueta como artefacto de investigacion, no listo para produccion y no elegible para publicacion. La unica evaluacion disponible es una perdida en el conjunto reservado de 4,182 frente a una perdida final de entrenamiento de 0,045, lo que sugiere un fuerte sobreajuste (memorizacion) del conjunto de entrenamiento. No se han ejecutado benchmarks estandar.

Su relevancia actual es limitada y de caracter documental: sirve como ejemplo de adaptador pequeno con trazabilidad de evidencias declarada (licencia presente, base declarada por el adapter_config, entrenamiento y evaluacion sin firma, sin benchmarks), y advierte explicitamente contra su uso en decisiones autonomas o de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5; adaptador en proyecciones de atencion q/k/v/o |
| Parametros totales | No disponible (adaptador LoRA, r=16, alpha=32; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo incluye dos ficheros GGUF de linaje desconocido: un LM de 541.903.392 bytes y un proyector de vision mmproj de 207.346.048 bytes) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT en `final/`); GGUF en `blobs/` (linaje no verificado) |

## Arquitectura y entrenamiento

El artefacto entrenado es un adaptador LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion q/k/v/o del modelo base Qwen/Qwen3.5-0.8B, con PEFT 0.22.0. El entrenamiento se realizo en CUDA sobre una unica NVIDIA RTX 4090 (torch 2.11, CUDA 12.8), segun `progress/gpu.json`; el proveedor de computo no esta identificado. Se registran 34 filas de entrenamiento, 7 reservadas y 300 pasos, con una perdida final de entrenamiento de 0,045 y una perdida reservada de 4,182.

El repositorio incluye ademas dos ficheros GGUF cuyo linaje y relacion con el adaptador son desconocidos: un modelo de lenguaje de 541.903.392 bytes con nombre embebido "Chaski Live Merge" (arquitectura Qwen3.5, ~773M) y un proyector de vision mmproj de 207.346.048 bytes con nombre embebido "A11Oy_Mini_R2". No hay evidencia firmada de entrenamiento ni de evaluacion, no se ejecutaron benchmarks estandar y no se declara aceleracion en tiempo de ejecucion.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Qwen3.5-0.8B (capacidades heredadas del base, no verificadas para el adaptador).
- El adaptador se limita a las proyecciones de atencion; no se documentan capacidades adicionales especificas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; existe un mmproj GGUF de linaje desconocido que no se puede atribuir a este adaptador.

## Casos de uso

- Estudio de sobreajuste en adaptadores pequenos: el caso de uso mas realista es analizar la brecha entre perdida de entrenamiento (0,045) y perdida reservada (4,182) como ejemplo didactico de memorizacion con datasets muy pequenos.
- Experimentacion academica con PEFT/LoRA: reproducir el flujo de carga del adaptador sobre Qwen/Qwen3.5-0.8B con `PeftModel.from_pretrained(..., subfolder="final")` para estudiar configuraciones r=16/alpha=32 en proyecciones q/k/v/o.
- Pruebas de infraestructura de evaluacion: usar el repositorio como caso de prueba para pipelines que verifiquen trazabilidad de evidencias (licencia, base declarada, logs sin firma, ausencia de benchmarks).
- Validacion de carga de adaptadores en entornos de investigacion: comprobar que el flujo de carga con subcarpeta `final/` funciona en transformers + peft antes de aplicar adaptadores mayores.
- Analisis de artefactos GGUF no verificados: inspeccionar los ficheros GGUF incluidos para estudiar como se documenta (o no) el linaje de pesos en repositorios de investigacion.
- Docencia sobre riesgos de publicacion: ilustrar por que un adaptador con 34 ejemplos y sin benchmarks no debe marcarse como listo para produccion.

No se recomienda ningun caso de uso en produccion, decisiones autonomas ni entornos de alto riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente `standard_benchmarks: NOT_RUN`. La unica metrica registrada es la perdida:

| Metrica | Valor |
|---|---|
| Perdida final de entrenamiento | 0,045 |
| Perdida en conjunto reservado (7 filas) | 4,182 |
| Benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) | No ejecutados |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el modelo base Qwen/Qwen3.5-0.8B (~0,8B parametros) cabe holgadamente en GPU de consumo, pero el adaptador no se ha probado en servicio.
- GPU recomendadas: no documentadas. El entrenamiento se realizo en una RTX 4090; no se declara aceleracion en tiempo de ejecucion.
- Cabe en GPU de consumo: previsiblemente si, al heredar el tamano del base (~0,8B), aunque no hay verificacion en la informacion disponible.
- Opciones de despliegue: carga via transformers + peft (subcarpeta `final/`); existen GGUF en `blobs/` de linaje desconocido, por lo que no se puede confirmar su uso con llama.cpp, Ollama o similares. vLLM y TGI no estan documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A11OY-MINI (adaptador sobre Qwen3.5-0.8B) | No disponible (LoRA r=16) | No disponible | Sin benchmarks; perdida reservada 4,182 | Apache 2.0 | Hugging Face, 155 descargas |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros adaptadores LoRA pequenos de investigacion | Variable | No disponible | Habitualmente sin benchmarks publicados | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor declara `production_ready: false` y `publication_eligible: false`.
- Sobreajuste probable: perdida reservada de 4,182 frente a 0,045 en entrenamiento con solo 34 ejemplos sugiere memorizacion; no usar en decisiones autonomas o de alto riesgo.
- Sin benchmarks estandar ni evaluacion firmada; la evaluacion es solo de perdida sobre 7 filas.
- El repositorio raiz no contiene pesos de modelo completo: `AutoModelForCausalLM.from_pretrained("SZLHOLDINGS/A11OY-MINI")` no funciona; hay que cargar el adaptador desde `final/` sobre el base.
- Los GGUF incluidos (LM y mmproj) tienen linaje y relacion con el adaptador desconocidos; no atribuirles capacidades de vision ni de generacion del adaptador.
- Idioma limitado a ingles.
- Sesgos conocidos: no documentados.
- Riesgo de alucinacion: no evaluado; con un adaptador memorizado y sin benchmarks, el riesgo no puede acotarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial del adaptador, pero deben verificarse las condiciones del modelo base Qwen/Qwen3.5-0.8B, no incluidas en esta informacion.
- Sin evidencia de aceleracion en tiempo de ejecucion ni de despliegue en servidores GPU.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/A11OY-MINI
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GitHub citado (sin commit enlazado): a11oy
- Revision del borrador en el Hub: 91c318fb7c9b83e45a2c73eb9a5de918c610fde2
