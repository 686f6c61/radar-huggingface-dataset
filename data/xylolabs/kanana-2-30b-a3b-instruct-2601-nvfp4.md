# Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4

## Resumen

`Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4` es la version cuantizada en NVFP4 (W4A16) del modelo instructivo `kakaocorp/kanana-2-30b-a3b-instruct-2601` de Kakao. Se trata de una cuantizacion de solo pesos publicada por Xylolabs que reduce el peso de los ficheros a 18,03 GB manteniendo una fidelidad alta respecto al BF16 original (KL media de 0,09028 y 88,39 % de acuerdo top-1 sobre ventanas de 512 tokens).

El modelo base pertenece a la familia Kanana-2, disenada especificamente para IA agentica, con mejoras en tool calling, seguimiento de instrucciones complejas y razonamiento logico. Emplea una arquitectura MoE con MLA (Multi-head Latent Attention), 30B parametros totales y 3B activos, con una ventana de contexto nativa de 32.768 tokens y soporte para seis idiomas (coreano, ingles, japones, chino, tailandes y vietnamita).

Su relevancia ahora es practica: permite servir un modelo MoE de 30B en una unica GPU de memoria compartida tipo NVIDIA DGX Spark usando vLLM con `--quantization modelopt_fp4`, algo inviable en BF16 por el tamano de los pesos. La licencia Kanana heredada del modelo base impone obligaciones de cumplimiento adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con MLA (Multi-head Latent Attention), tipo `deepseek_v3`; 48 capas, 1 capa densa |
| Parametros totales | 30B (segun model card del modelo base) |
| Parametros activos | 3B (6 expertos seleccionados de 128, mas 2 expertos compartidos) |
| Longitud de contexto | 32.768 tokens (nativo, segun model card del modelo base; `--max-model-len 32768` en el ejemplo de vLLM) |
| Tipos de cuantizacion | NVFP4 W4A16 (solo pesos, sin escalas de activacion); etiquetado como 8-bit/modelopt en los tags del repo |
| Idiomas soportados | Coreano, ingles, japones, chino, tailandes y vietnamita (segun model card del modelo base); tokenizer nuevo, mas de un 30 % de eficiencia en coreano |
| Licencia | Kanana License (`license: other`, `license_name: kanana-license`) |
| Formato de pesos | safetensors (5 shards, 18,03 GB en total), compatible con transformers y vLLM |

Datos adicionales del modelo base: vocabulario de 128.256 tokens. Tamano del repo: 18,0 GB. Modelo base exacto: `kakaocorp/kanana-2-30b-a3b-instruct-2601` (commit `4a781fe502`).

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) y atencion MLA, la misma estructura que usa la familia DeepSeek V3 (tag `deepseek_v3` en el repo). Consta de 48 capas, de las cuales 1 es densa; 128 expertos con 6 seleccionados por token y 2 expertos compartidos, lo que da 3B parametros activos sobre un total de 30B. Esto reduce el coste por token en inferencia respecto a un modelo denso equivalente y permite alto throughput con memoria contenida.

La cuantizacion de Xylolabs es NVFP4 W4A16, generada con el pipeline `modelopt` y servida mediante `modelopt_fp4` en vLLM. Las capas que vLLM fusiona comparten una unica escala y los ficheros no incluyen escalas de activacion: es una cuantizacion de pesos unicamente. Segun la model card, con activaciones en 4 bits adicionales la perplejidad empeora (14,0 y 21,4 frente a 13,2 y 20,5 con solo pesos). No hay informacion disponible sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada; la model card del modelo base solo indica que no se usaron datos de usuarios de Kakao en preentrenamiento ni postentrenamiento.

## Capacidades

- Generacion de texto conversacional en modo instruct, con seguimiento de instrucciones complejas.
- Tool calling y function calling, con enfasis explicito de la familia Kanana-2 en IA agentica.
- Razonamiento multi-paso y agentes; el modelo base introduce variantes de razonamiento con "etiquetas think".
- Razonamiento logico y resolucion de problemas complejos.
- Multilingue en seis idiomas: coreano, ingles, japones, chino, tailandes y vietnamita.
- Contexto largo de hasta 32.768 tokens para documentos extensos o conversaciones de muchos turnos.
- Compatible con `text-generation-inference`, `transformers` y endpoints compatibles.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente multi-turno en coreano o japones: el modelo gestiona conversaciones largas gracias a los 32.768 tokens de contexto y a un tokenizador optimizado para coreano con mas de un 30 % de eficiencia.
- Agentes con tool calling en producción: puede orquestar llamadas a APIs y funciones dentro de `vLLM` con el backend `modelopt_fp4`, con el compromiso de 3B activos por token que da throughput alto.
- Razonamiento sobre documentos extensos: analisis de contratos, informes o documentacion tecnica en varios idiomas, aprovechando la ventana de 32K y el enfoque de la familia en razonamiento deliberado con "etiquetas think".
- Despliegue en hardware de un solo nodo o DGX Spark: la cuantizacion W4A16 de 18,03 GB permite servir el modelo en una GPU con memoria compartida con la CPU, escenario confirmado en la model card.
- Evaluacion de fidelidad de cuantizacion: util como referencia por sus metricas KL y top-1 frente a BF16 sobre WikiText-2 y conjuntos de chat.
- Pipeline de agentes de codigo: la model card incluye un prompt listo para agentes de programacion, lo que sugiere uso como asistente via API self-provisionada.
- Traduccion y localizacion en el arbol de idiomas soportado (KR/EN/JA/ZH/TH/VI) en entornos donde no se dispone de API externa.

## Benchmarks y rendimiento

Datos publicados por Xylolabs comparando la cuantizacion NVFP4 (W4A16) con el BF16 original sobre 80 ventanas de WikiText-2, 35 de chat y 39 de held-out de 512 tokens:

| Quant | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 18,03 GB | 0,07783 | 0,08465 | 0,10835 | 0,09028 | 88,39 % | 7/7 (BF16 7/7) |

Perplejidad servida en vLLM sobre NVIDIA DGX Spark:

| Configuracion | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos | 13,2 | 20,5 |
| BF16 | - | 13,0 | 20,2 |

Adicionando activaciones de 4 bits, la perplejidad sobre DGX Spark sube a 14,0 y 21,4. Los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` del repo contienen los numeros sin redondear y mas variantes de cuantizacion.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos NVFP4 ocupan 18,03 GB; con overhead de KV cache y activaciones para 32K de contexto hay que prever margen adicional. La model card usa `--gpu-memory-utilization 0.8` en DGX Spark, donde la memoria se comparte con la CPU; en una GPU con memoria propia puede omitirse.
- GPU recomendadas: validado en un NVIDIA DGX Spark (una GPU) con vLLM 0.35.0rc1.dev1031; por memoria, encaja en GPU de 24 GB o mas si se ajusta la longitud de contexto, y es holgado en A100 40/80GB, H100 y L40S.
- GPU de consumo: 18 GB de pesos requieren al menos una RTX 3090/4090 de 24 GB; no se documentan pruebas en estas tarjetas ni soporte de kernels NVFP4 en GeForce.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando incluido en la model card); compatible con `text-generation-inference` y con `transformers` como libreria; no se documenta soporte de llama.cpp ni Ollama para formato NVFP4.
- Latencia y throughput: no disponibles; solo se cita como argumento que el diseno MoE con 3B activos busca alto throughput.
- Tamano de repo: 18,0 GB; la descarga incluye cinco shards reemplazados en el changelog del 2026-12-23.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| Xylolabs kanana-2-30b-a3b NVFP4 | 30B | 3B | 32K | NVFP4 W4A16, safetensors | Kanana License | HF, vLLM `modelopt_fp4` |
| kakaocorp/kanana-2-30b-a3b-instruct-2601 (BF16) | 30B | 3B | 32K | BF16, safetensors | Kanana License | HF, transformers, TGI |
| kanana-2-30b-a3b-2601 (variante de razonamiento) | 30B | 3B | 32K | BF16, safetensors | Kanana License | HF |
| kanana-2-30b-a3b (release 2025/12) | 30B | 3B | no disponible en la informacion | safetensors | Kanana License | HF |

Las cifras de rendimiento entre cuantizado y BF16 solo estan disponibles para el NVFP4 de Xylolabs frente a su base BF16 (KL media 0,09028, top-1 88,39 %); el resto de comparativas con modelos de otras familias no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cuantiza pesos: la activacion no esta cuantizada, y la model card advierte de que anadir activaciones de 4 bits degrada la perplejidad (14,0/21,4 frente a 13,2/20,5).
- El changelog indica que el 2026-12-23 se reemplazaron los cinco shards; descargas anteriores producen resultados distintos. Las capas fusionadas por vLLM comparten una unica escala.
- Licencia Kanana: `license: other`, `license_name: kanana-license`; el uso debe cumplir las leyes aplicables y las Guidelines for Responsible AI de Kakao, obligacion que se extiende a cualquiera a quien se cedan los ficheros. No es una licencia permisiva tipo MIT/Apache.
- Riesgo de alucinacion y sesgos evaluados no documentados en la informacion proporcionada.
- Cobertura de idiomas limitada a seis (KR/EN/JA/ZH/TH/VI); no hay datos de calidad en espanol ni en otros idiomas.
- Compatibilidad limitada: el despliegue documentado es vLLM con backend `modelopt_fp4`; no se documenta soporte en llama.cpp u Ollama.
- El recuento de parametros aparece sin verificar en los metadatos del repo; el tamano de 30B/3B procede de la model card del modelo base.
- Las metricas de fidelidad de cuantizacion (KL, top-1, perplejidad) no equivalen a desempeno en tareas reales; no hay benchmarks de tareas publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct-2601
- Coleccion Kanana-2: https://huggingface.co/collections/kakaocorp/kanana-2
- BLOG de preentrenamiento de Kanana-2: https://tech.kakao.com/posts/807
- Blog de postentrenamiento de Kanana-2: https://tech.kakao.com/posts/808
- Teaser blog de Kanana-2: https://tech.kakao.com/posts/804
- Repositorio del pipeline de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guias de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Benchmarks detallados: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-NVFP4/blob/main/accuracy-by-size.csv
