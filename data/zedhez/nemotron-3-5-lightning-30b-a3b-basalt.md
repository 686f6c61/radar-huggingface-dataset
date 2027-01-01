# ZedHez/Nemotron-3.5-Lightning-30B-A3B-Basalt

## Resumen
Nemotron-3.5-Lightning-30B-A3B-Basalt es un paquete de pesos cuantizados en formato `.basalt` del checkpoint oficial `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4`, publicado por ZedHez para el motor de inferencia Basalt orientado a GPUs Blackwell. El modelo base es un transformer híbrido de NVIDIA de tipo Mamba-2 con atención GQA sin codificación posicional explícita (NoPE) y mezcla de expertos dispersa, con 30B parámetros totales y aproximadamente 3B activos por token. La variante Basalt añade decodificación especulativa integrada en el mismo fichero mediante un drafter DFlash cuantizado en planos NVFP4.

El interés de este paquete es de rendimiento y despliegue: reduce el tamaño en disco a 16,99 GiB (perfil FP4-dense) o 17,44 GiB (perfil MXFP8-dense), frente a los 18,43 GiB del GGUF oficial más ligero, y mantiene todos los expertos enrutados (15,39 GiB) residentes en VRAM sin copias en RAM del host ni sincronizaciones con CPU. En una única RTX 5090 con 16K de contexto y decodificación greedy sobre prompts sin caché, el autor reporta 631,8 tok/s en prompt canónico (1,58x sobre el mejor GGUF oficial) y 852,3 tok/s en prompts de prosa, código y matemáticas (1,62x). Todo ello con licencia OpenMDW-1.1 y soporte declarado para seis idiomas: inglés, español, francés, alemán, italiano y japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Mamba-2 + atención GQA NoPE + MoE disperso |
| Parametros totales | 30B (serie 30B-A3B) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 16K medido en los benchmarks del paquete; extracción needle 4K-64K; máximo no disponible |
| Tipos de cuantizacion | NVFP4 en expertos; denso en FP4 (Ultra-Slim) o MXFP8 (Balanced); embeddings de tokens en Q8_0 mapeados en host; drafter DFlash en NVFP4 |
| Idiomas soportados | en, es, fr, de, it, ja (según model card; el campo de idiomas de la ficha de HF figura como no disponible) |
| Licencia | openmdw-1.1 |
| Formato de pesos | `.basalt` (Basalt Packs); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo base es un híbrido de Mamba-2 y atención GQA sin posición explícita (NoPE) con capas de mezcla de expertos dispersa, de ahí la nomenclatura 30B-A3B: 30B parámetros totales y unos 3B activos por token. Es un modelo puramente de texto, sin torre de visión ni codificador de audio. Sobre esa base, el paquete de ZedHez no modifica la arquitectura, sino que reempaqueta los pesos NVFP4 oficiales en ficheros `.basalt` con dos perfiles de precisión: uno Ultra-Slim con capas densas en FP4 y expertos en NVFP4, y otro Balanced con capas densas en MXFP8 y menor divergencia KL respecto al GGUF oficial.

La innovación técnica del paquete está en el motor: el drafter DFlash se cuantiza en planos NVFP4 y se ejecuta en los tensor cores FP4 de Blackwell mediante un kernel `window_gemm` (unos 0,57 ms por bloque de borrador), con un `argmax` vectorizado que sustituye al softmax de vocabulario completo y su ordenación. Los embeddings de tokens se almacenan en Q8_0 mapeados en memoria del host, lo que reduce a la mitad la RAM de host y los bytes PCIe por búsqueda respecto a BF16. No se aportan datos sobre el dataset de entrenamiento original, número de tokens, ni sobre fases de RLHF o DPO.

## Capacidades
- Generación de texto en inglés, español, francés, alemán, italiano y japonés.
- Razonamiento, código y matemáticas, con evaluación documentada en MATH-500 por nivel de dificultad.
- Decodificación especulativa integrada en el propio paquete (ventana `--spec` por defecto de 4), verificada token a token contra `--spec 0` en modo greedy.
- Recuperación en contexto largo: prueba needle-in-a-haystack entre 4K y 64K tokens.
- Servidor HTTP compatible con la API de OpenAI, verificado en el informe de benchmarks.
- Capacidades de tool calling y agentes: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el modelo es solo de texto.

## Casos de uso
- Despliegue local de alta velocidad en RTX 5090: el paquete completo cabe en 16,99-17,44 GiB y alcanza 631,8-852,3 tok/s sin reutilización de caché de prefijo, por lo que es adecuado para asistentes interactivos en una única GPU de consumo con arquitectura Blackwell.
- Servidor compatible con OpenAI en estaciones de trabajo: el paquete pasa la verificación de servidor HTTP compatible con OpenAI, de modo que puede sustituir a endpoints en la nube en prototipos con SDK de OpenAI ya integrados.
- Generación de código en pipelines de CI/CD: el rendimiento de decodificación en prompts de código (dentro de la métrica de 852,3 tok/s sobre prosa, código y matemáticas) y el tamaño reducido permiten usarlo como backend de revisión o autocompletado en máquinas con una sola GPU.
- Análisis de documentos largos: el modelo se evalúa en recuperación tipo needle desde 4K hasta 64K tokens, útil para extracción de datos en contratos, informes o expedientes que superan la ventana nominal de 16K del benchmark de velocidad.
- Atención al cliente multilingüe: cubre los seis idiomas declarados (en, es, fr, de, it, ja) y la cuantización FP4/MXFP8 reduce el coste de servir conversaciones concurrentes en una GPU de consumo.
- Investigación sobre cuantización y decodificación especulativa: el paquete incluye métricas de fidelidad (KLD sobre vocabulario completo, perplejidad y acuerdo top-1), lo que lo convierte en material reutilizable para comparar NVFP4 frente a GGUF bajo condiciones idénticas.
- Evaluación de motores de inferencia: el autor publica gráficas de escalado de prefill de 128 a 8K tokens y de carga sostenida de 120 s con consumo y temperatura, útiles para dimensionar despliegues en Blackwell.

## Benchmarks y rendimiento

| Metric | Official GGUF (best measured) | This Basalt Pack (best measured) | Speedup |
| --- | ---: | ---: | ---: |
| Fresh canonical prompt decode (256 greedy tokens) | 401.1 tok/s | 631.8 tok/s | 1.58x |
| Domain prompts decode (prose / code / math) | 525.9 tok/s | 852.3 tok/s | 1.62x |
| Smallest package size on disk | 18.43 GiB (GGUF) | 16.99 GiB (drafter built in) | 1.44 GiB smaller |

Mediciones realizadas en una RTX 5090 (GPU 3), contexto de 16K, decodificación greedy y prompts nuevos sin reutilización de caché de prefijo. El borrador de decodificación especulativa consume aproximadamente 0,57 ms por bloque con `window_gemm` en tensor cores FP4. El informe incluye además pruebas de fidelidad de salida (KLD, perplejidad y acuerdo top-1 sobre WikiText, código y matemáticas con 6.144 tokens cada uno), needle retrieval de 4K a 64K, carga sostenida de 120 s con consumo y temperatura, y ocho suites de capacidades frente al GGUF oficial con MTP; los valores numéricos de esas suites no aparecen en la información disponible y solo se publican como gráficas.

## Requisitos de hardware
- VRAM: el paquete Ultra-Slim ocupa 16,99 GiB y el Balanced 17,44 GiB en disco; los 15,39 GiB de expertos enrutados residen íntegramente en VRAM, por lo que se necesita una GPU con al menos 24 GB para trabajar con margen a 16K de contexto.
- GPU recomendadas: RTX 5090 (arquitectura Blackwell) es el hardware de referencia y el único validado en los benchmarks publicados; no hay medidas en A100, H100 ni RTX 4090.
- GPU de consumo: sí cabe en una RTX 5090, pero los kernels NVFP4 y `window_gemm` dependen de los tensor cores FP4 de Blackwell, de modo que GPUs anteriores probablemente no puedan ejecutar el paquete.
- Despliegue: motor Basalt con ficheros `.basalt` y `basalt_config.json`, más servidor HTTP compatible con la API de OpenAI; no se ha validado con vLLM, llama.cpp, Ollama ni TGI (las comparaciones son contra el GGUF oficial en llama.cpp, no ejecuciones de este paquete).
- Rendimiento: 631,8 tok/s en prompt canónico y 852,3 tok/s en prompts de dominio, con ventana especulativa por defecto de 4; se documenta el barrido de tamaño de ventana en las gráficas del repositorio.
- RAM de host: los embeddings Q8_0 mapeados en host reducen a la mitad la RAM necesaria frente a BF16, pero no se publica la cifra absoluta; latencia de primer token no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZedHez/Nemotron-3.5-Lightning-30B-A3B-Basalt (este paquete) | 30B totales / 3B activos | 16K en benchmarks; needle hasta 64K | 631,8-852,3 tok/s en 1x RTX 5090 | openmdw-1.1 | Hugging Face, formato `.basalt` |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 | 30B totales / 3B activos | No disponible | Base oficial; sin decodificación especulativa integrada en el fichero | openmdw-1.1 | Hugging Face |
| GGUF oficial (ggml-org / NVIDIA) en llama.cpp | 30B totales / 3B activos | 16K en benchmarks | 401,1-525,9 tok/s en 1x RTX 5090; 18,43 GiB | openmdw-1.1 | Hugging Face, formato GGUF |

La comparación directa solo está disponible frente al checkpoint oficial NVFP4 y frente a las distribuciones GGUF oficiales bajo llama.cpp, ambos medidos en las mismas GPUs, prompts y condiciones. No se han publicado comparaciones con otras familias de modelos del mismo tamaño.

## Limitaciones y advertencias
- Es un modelo solo de texto: no tiene capacidades de visión ni de audio.
- La ventana de contexto nominal en los benchmarks de velocidad es de 16K; la prueba needle llega a 64K, pero no se especifica la longitud máxima de entrenamiento.
- El paquete depende del motor Basalt y de GPUs Blackwell; puede no ser portable a hardware NVIDIA anterior ni a otros frameworks de inferencia.
- Los benchmarks de capacidades se publican únicamente como gráficas; no hay cifras textuales de MMLU, HumanEval, GSM8K ni MATH-500 en la información disponible, por lo que no conviene citar valores concretos.
- El perfil Ultra-Slim FP4-dense tiene mayor divergencia KL respecto al GGUF oficial que el perfil Balanced MXFP8-dense; para aplicaciones sensibles a la fidelidad de salida conviene el segundo.
- No hay información sobre sesgos, riesgo de alucinación ni sobre si el modelo base ha recibido ajuste de alineamiento.
- La licencia OpenMDW-1.1 es una licencia de pesos abiertos de NVIDIA; es necesario revisar sus términos de uso comercial, atribución y redistribución antes de producción.
- No se publican datos de latencia de primer token ni de rendimiento con carga concurrente en el servidor HTTP.
- El repo ocupa 37,0 GB en Hugging Face, muy por encima de los 16,99-17,44 GiB de cada paquete, debido a los ficheros adicionales y gráficas.

## Enlaces
- Hugging Face: https://huggingface.co/ZedHez/Nemotron-3.5-Lightning-30B-A3B-Basalt
- Modelo base oficial: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Colección Basalt Blackwell: https://huggingface.co/collections/ZedHez/nemotron-35-on-basalt-blackwell-6b33e9706259c1510fa60581
- Dataset de benchmarks y motor: https://huggingface.co/datasets/ZedHez/Nemotron-3.5-Basalt-Benchmarks
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Búsqueda de modelos Nemotron-3.5 en Hugging Face: https://huggingface.co/models?search=Nemotron-3.5
