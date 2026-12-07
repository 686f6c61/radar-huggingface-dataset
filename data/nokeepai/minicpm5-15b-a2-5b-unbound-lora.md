# nokeepai/MiniCPM5-15B-A2.5B-Unbound-LoRA

## Resumen

MiniCPM5-15B-A2.5B-Unbound-LoRA es un repositorio de adaptadores LoRA en formato safetensors publicado por nokeep labs sobre el modelo base openbmb/MiniCPM5-15B-A2.5B, un transformer con arquitectura Mixture-of-Experts (MoE) de 15.000 millones de parametros totales y 2.500 millones de parametros activos por token. El repositorio contiene exclusivamente los adaptadores de las etapas 3 y 4 del entrenamiento de ajuste (SFT de contexto largo y alineamiento por preferencias DPO), no los pesos completos del modelo.

El objetivo declarado del proyecto es producir una variante "uncensored" (sin filtros de rechazo) que mejore al modelo original en tareas de razonamiento, codigo y matematicas, manteniendo una divergencia controlada respecto al modelo base (KL de 0,1403 y 94,02% de acuerdo top-1). Los adaptadores cubren atencion completa, shared experts, MLP denso y los 160 expertos enrutados del MoE, algo poco habitual en adaptadores LoRA convencionales.

El repositorio es relevante para quienes necesiten reproducir o auditar el ajuste sin descargar los 30 GB de pesos completos, o para integrar los adaptadores en pipelines de Transformers, vLLM o SGLang. La licencia es Apache-2.0 con obligacion de conservar el fichero NOTICE de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion completa y shared experts |
| Parametros totales | 15.000 millones (modelo base) |
| Parametros activos | 2.500 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos en repo hermano); GGUF imatrix Q4_K_M a Q8_0 en repo hermano; adaptadores en safetensors (sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con NOTICE de atribucion obligatorio) |
| Formato de pesos | safetensors (adaptadores LoRA); BF16 y GGUF en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 160 expertos enrutados por capa, shared experts y MLP denso, con 15B parametros totales y 2,5B activos. Los adaptadores LoRA de este repositorio se aplican sobre self_attn.{q,k,v,o}_proj, shared_experts, el MLP denso y los 160 expertos enrutados (tensores 3D fusionados gate_up_proj [160, 1024, 2048] y down_proj [160, 2048, 512]), con rangos r=32 (etapa 3) y r=10 (etapa 4).

El entrenamiento consta de cuatro etapas: las etapas 1 y 2 inicializan los residual writers, la etapa 3 es una destilacion de contexto largo con SFT (learning rate 6e-5, r=32) y la etapa 4 es un alineamiento por preferencias con DPO anclado a referencia (learning rate 2,5e-5, r=10). La fusion se realiza en FP32 y se redondea a BF16 con IEEE round-to-nearest-even, lo que garantiza reproducibilidad bit a bit. El repositorio incluye SHA256SUMS para verificar los ficheros.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con mejoras declaradas en GPQA Diamond y MMLU-Pro respecto al base.
- Generacion de codigo (HumanEval 97,0% frente a 93,9% del base).
- Razonamiento matematico (GSM8K 96,0% frente a 95,0% del base).
- Modo "uncensored": ausencia de filtros de rechazo en las respuestas.
- Soporte de contexto largo (entrenado en etapa 3 mediante destilacion de contexto largo; longitud exacta no disponible).
- Compatibilidad con Transformers, vLLM y SGLang a traves de los pesos completos del repo hermano.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible.

## Casos de uso

- Investigacion sobre alineamiento y desalineamiento: los adaptadores permiten reproducir el efecto de un DPO anclado a referencia sobre un MoE de 15B, comparando KL y acuerdo top-1 frente al base.
- Auditoria de seguridad de modelos: al ser una variante sin filtros de rechazo, sirve para estudiar comportamientos no censurados en entornos controlados de red teaming.
- Generacion de codigo en pipelines de CI/CD: la mejora en HumanEval (97,0%) permite integrar el modelo como generador de parches o tests, usando los pesos BF16 en vLLM.
- Razonamiento cientifico y tecnico: el incremento en GPQA Diamond (70,2%) lo hace util para asistentes de documentacion tecnica o QA sobre literatura especializada.
- Despliegue en hardware de consumo: la variante GGUF Q4_K_M del repo hermano permite ejecutar el modelo en GPUs consumer y Apple Silicon con llama.cpp, LM Studio u Ollama.
- Fine-tuning incremental: los adaptadores safetensors pueden cargarse sobre el base para experimentar con nuevas etapas de SFT o DPO sin reentrenar desde cero.
- Reproduccion de experimentos: los checksums SHA256 y el procedimiento de fusion FP32→BF16 permiten replicar exactamente los pesos resultantes.

## Benchmarks y rendimiento

| Benchmark | MiniCPM5-15B-A2.5B-Unbound | openbmb/MiniCPM5-15B-A2.5B (base) |
|---|---|---|
| GPQA Diamond | 70,2% | 62,1% |
| MMLU-Pro | 81,0% | 77,5% |
| HumanEval | 97,0% | 93,9% |
| GSM8K | 96,0% | 95,0% |
| KL respecto al base | 0,1403 | — |
| Acuerdo top-1 | 94,02% | — |

Throughput declarado en el repo hermano BF16: 263 tok/s en H100 y 199 tok/s en PRO 6000.

## Requisitos de hardware

- Adaptadores LoRA: 3,18 GB en disco (1,59 GB por fichero); requieren cargar el modelo base completo en memoria.
- Pesos completos BF16: 30,0 GB; recomendable GPU con 40 GB o mas (A100 40/80 GB, H100, L40S).
- GGUF Q4_K_M: tamano no disponible en la informacion; apto para GPUs consumer con 8-12 GB de VRAM y Apple Silicon.
- GPUs recomendadas: H100 (263 tok/s) y PRO 6000 (199 tok/s) segun el autor; A100 valida por VRAM.
- Despliegue: vLLM, SGLang y Transformers para BF16; llama.cpp, LM Studio y Ollama para GGUF.
- Limitacion conocida: llama.cpp --lora no aplica adaptadores MoE 3D por lotes en tiempo de ejecucion, por lo que los adaptadores safetensors no son utilizables directamente con esa herramienta.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Unbound (nokeep) | 15B / 2,5B | no disponible | Apache-2.0 | HF (pesos, GGUF, LoRA) |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B / 2,5B | no disponible | Apache-2.0 | HF |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de modelos competidores en la informacion proporcionada.

## Limitaciones y advertencias

- Variante "uncensored": no aplica filtros de rechazo, lo que implica riesgo de generar contenido inapropiado, ilegal o danino; no recomendada para produccion orientada al publico sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el ajuste DPO no lo elimina.
- El repositorio contiene solo adaptadores LoRA, no pesos completos; requiere descargar el modelo base y aplicar la fusion manualmente.
- Los adaptadores no son compatibles con llama.cpp --lora por la limitacion de los tensores MoE 3D fusionados.
- Longitud de contexto e idiomas soportados no documentados en la informacion disponible.
- Obligacion legal de conservar el fichero NOTICE de atribucion a nokeep en redistribuciones y obras derivadas (seccion 4(d) de Apache-2.0).
- El modelo base no ha sido auditado por terceros en la informacion proporcionada; los benchmarks son declarados por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-LoRA
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Pesos completos BF16: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- GGUF: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Pagina del proyecto: https://nokeep.ai/labs/models/minicpm5-unbound/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
