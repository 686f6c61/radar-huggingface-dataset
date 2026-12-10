# Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16

## Resumen

Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16 es un empaquetado de cuantizacion del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, preparado por el autor independiente Youssofal para su motor de inferencia MTPLX sobre Apple Silicon. El modelo base es un Mixture-of-Experts hibrido de 35.000 millones de parametros totales con 3.000 millones activos por token, 256 expertos enrutados (8 activos mas 1 compartido), una tabla de embeddings n-gram de 20.000 millones de parametros, una cabeza nativa de prediccion multi-token (MTP) de 2.000 millones para decodificacion especulativa y una ventana de contexto de 1.048.576 tokens con codificador de vision de 333 tensores.

Este pack concreto aplica cuantizacion de 8 bits al cuerpo del modelo y a la cabeza MTP, mantiene hiperconexiones y normas en FP16 nativo y preserva el torre de vision completa en FP16. Su razon de ser es tecnica: las GPU de Apple M1 y M2 carecen de unidades de computo BF16, por lo que ejecutar un checkpoint BF16 obliga a conversiones software en cada tensor. Esta variante ofrece precision nativa FP16 en esas generaciones sin penalizacion de calidad medible.

La relevancia actual del pack es acotada y especifica: esta pensado para Macs con 64 GB a 192 GB de memoria unificada que quieran ejecutar localmente un modelo multimodal de 35B con contexto de un millon de tokens y decodificacion especulativa. No es un checkpoint generico para GPU CUDA ni un modelo nuevo, sino una distribucion optimizada para un runtime propietario (MTPLX 3.0) y un hardware concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) hibrido multimodal con cabeza MTP |
| Parametros totales | 35B nominales (10.563.277.203 en safetensors del repo, sin tabla n-gram ni vision) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 8-bit en cuerpo y cabeza MTP; FP16 en hiperconexiones, escalas, normas y vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mtplx) |
| Expertos | 256 enrutados, 8 activos + 1 compartido |
| Tabla n-gram | 20B parametros (12,80 GB, streaming desde SSD en 64-128 GB) |
| Vision | 333 tensores, FP16 completo |
| Tamano del repo | 52,2 GB (39,40 GB pesos sin n-gram) |
| Memoria minima | 40 GiB residente (64 GB Mac); 52 GiB en M2 Ultra 192 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados de los que se activan 8 por token mas un experto compartido, lo que da 3B parametros activos sobre 35B totales. Incorpora una tabla de embeddings n-gram de 20B parametros que actua como memoria asociativa de secuencias, y una cabeza nativa de prediccion multi-token (MTP) de 2B parametros que sirve como borrador para decodificacion especulativa. El codificador de vision consta de 333 tensores en el pack. La ventana de contexto nativa alcanza 1.048.576 tokens.

Este empaquetado concreto no reentrena el modelo: cuantiza el cuerpo y la cabeza MTP a 8 bits, convierte todos los tensores de punto flotante (escalas de cuantizacion, hiperconexiones, normas y vision) a FP16 nativo, y verifica que los pesos enteros de 8 bits sean byte-identicos a la variante BF16 del mismo autor. La model card reporta 384/384 replay determinista bit-exacto y cero tensores BF16 residuales. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, numero de tokens, composicion ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline image-text-to-text, acepta imagenes y texto.
- Codigo: las etiquetas del repo incluyen coding y referencias a Claude Code, Codex, opencode, pi y hermes, lo que sugiere uso como backend de agentes de codigo.
- Prediccion multi-token (MTP): cabeza especulativa nativa para acelerar decodificacion.
- Vision: torre de 333 tensores preservada en FP16, sin fallbacks.
- Contexto largo: ventana de 1M tokens, con trazas de evaluacion hasta 64K.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo locales en Mac: el pack esta disenado para integrarse con herramientas tipo Claude Code, Codex u opencode en un MacBook Pro o Mac Studio, aprovechando la cabeza MTP para reducir latencia de decodificacion en sesiones multi-turno de hasta 32K tokens.
- Analisis de documentos e imagenes en local: el pipeline image-text-to-text con torre de vision FP16 permite procesar capturas, diagramas o PDFs renderizados sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Procesamiento de repositorios completos: con 1M tokens de contexto se pueden cargar arboles de codigo extensos o multiples ficheros en una sola pasada para tareas de revision o refactorizacion.
- Asistente de desarrollo en 64 GB: en un M1/M2 con 64 GB, la tabla n-gram se transmite desde SSD y el modelo cabe en 40 GiB residentes, lo que permite un asistente local permanente sin GPU dedicada.
- Evaluacion de calidad de cuantizaciones: investigadores pueden comparar la divergencia KL de este pack (0,0211) frente al BF16 upstream (0,0000) para estudiar el impacto de la cuantizacion 8-bit en modelos MoE multimodales.
- Reproducibilidad de inferencia: el replay determinista 384/384 bit-exacto facilita pipelines de evaluacion y CI donde se requiere que dos ejecuciones produzcan identicas distribuciones de salida.
- Prototipado de agentes multi-paso: la combinacion de contexto largo y decodificacion especulativa encaja en flujos de razonamiento encadenado con muchas llamadas a herramientas.

## Benchmarks y rendimiento

Los datos disponibles son de divergencia KL contra el modelo BF16 upstream (0,0000 nats), bajo temperature=1.0, top_p=0.95, top_k=20:

| Benchmark | KL | Top-1 |
|---|---|---|
| 12K Standard Benchmark | 0,0211 | 95,2% |
| 40 sesiones reales de coding (0-32K) | no disponible para este pack | no disponible |
| 12,8K trazas publicas de contexto largo (0-64K) | no disponible para este pack | no disponible |
| BF16 upstream (referencia) | 0,0000 | 100,0% |
| Optimized Quality BF16 (hermano) | 0,0213 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de KL miden fidelidad de la cuantizacion, no capacidad absoluta del modelo.

## Requisitos de hardware

- Memoria: minimo 40 GiB residentes en Macs de 64 GB (tabla n-gram en streaming desde SSD); 52 GiB totales en M2 Ultra de 192 GB con la tabla fijada en GPU.
- Pesos: 39,40 GB sin n-gram; descarga total de 52,20 GB.
- GPU: exclusivamente Apple Silicon M1 y M2 (M1, M1 Max, M1 Ultra, M2, M2 Max, M2 Ultra). En M3, M4 y M5 el autor recomienda la variante BF16.
- Consumer GPU: no aplica; no hay soporte CUDA en la informacion disponible.
- Despliegue: motor MTPLX 3.0 (app de Mac o comando `mtplx start`), que selecciona automaticamente builds FP16 en M1/M2 y BF16 en M3/M4/M5.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Optimized Quality FP16) | 35B totales / 3B activos | 1M | 0,0211 | Apache 2.0 | HF, motor MTPLX |
| Optimized Quality BF16 (mismo autor) | 35B / 3B | 1M | 0,0213 | Apache 2.0 | HF, motor MTPLX |
| Optimized Speed FP16 (mismo autor) | 35B / 3B | 1M | no disponible en el fragmento | Apache 2.0 | HF, motor MTPLX |
| Bare Speed FP16 (mismo autor) | 35B / 3B | 1M | 0,0379 lossless / 0,0388 S-Mode | Apache 2.0 | HF, motor MTPLX |
| Qwen4-35B-A3B upstream BF16 | 35B / 3B | 1M | 0,0000 (referencia) | Apache 2.0 | HF |

No se dispone de comparacion con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon M1/M2: en M3, M4 o M5 el autor recomienda la variante BF16; no hay soporte CUDA documentado.
- Dependencia de runtime propietario: requiere MTPLX 3.0, no vLLM, llama.cpp ni Ollama.
- Cuantizacion con perdida: divergencia KL de 0,0211 y 95,2% de acuerdo Top-1 frente al BF16, no es lossless.
- Gestion de memoria fragil: en Macs de 64-128 GB la tabla n-gram se transmite desde SSD, lo que puede afectar a latencia y desgaste del disco.
- Modelo base reciente y poco validado: cero descargas y cero likes en el momento de la ficha; sin benchmarks estandar publicados.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base Qwen4-35B-A3B.
- Idiomas: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el pack depende de un motor de inferencia de terceros cuyos terminos no se detallan.
- Verificar la integridad del repo (52,2 GB) antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality
- Variante Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Variante Bare Speed FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16
- Motor MTPLX: https://mtplx.com
