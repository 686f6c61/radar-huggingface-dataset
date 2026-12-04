# RTorney/GLM-5.3-Flash-Kurhah-GGUF

## Resumen

GLM-5.3-Flash-Kurhah-GGUF es una familia de cuantizaciones GGUF de alta eficiencia del modelo zai-org/GLM-5.3-Flash, publicada por el usuario RTorney. El modelo base es un transformer híbrido de tipo MoE con 144.184.942.846 parámetros totales, 45 capas, 288 expertos y capacidad de visión, distribuido originalmente en FP8 con un peso de 305,8 GiB. Esta ficha cubre la versión cuantizada, que reduce el peso hasta 86,62 GiB (nivel XS, sin poda) o 43,45 GiB (nivel Ultra, con poda REAP al 55 % de expertos).

El interés de esta publicación reside en su metodología de cuantización: calibración exacta por experto con imatrix sobre un corpus multilingüe de 786.432 tokens, PV-Tuning de paso 1 sobre las escalas de superbloque, destilación de conocimiento (GKD) desde el profesor FP8 oficial y poda por saliencia de activaciones (REAP) para encajar en 48 GiB de VRAM. El autor publica métricas de fidelidad frente al profesor (KLD, Top-1, Top-5, PPL) medidas sobre wikitext-2, lo que permite evaluar la degradación de forma cuantitativa.

Es relevante ahora porque demuestra que un MoE de 144.000 millones de parámetros con visión puede ejecutarse íntegramente en VRAM en configuraciones de consumo (2× RTX 3090) o en una sola GPU profesional de 96 GB, manteniendo una perplejidad cercana a la del modelo original. La licencia MIT del repositorio facilita su uso comercial, aunque las condiciones del modelo base deben verificarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con KDA, MLA, mHC y visión (45 capas, 288 expertos) |
| Parametros totales | 144.184.942.846 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ejemplo de uso con `-c 32768`) |
| Tipos de cuantizacion | GGUF: XS-288E-PV (86,62 GiB) y Ultra-128E-3090-PV (43,45 GiB); mmproj BF16 (1,10 GiB) |
| Idiomas soportados | no disponible (corpus de calibración multilingüe) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura híbrida que combina atención lineal KDA, atención multi-cabeza latente (MLA), mHC y una capa MoE con 288 expertos, además de un proyector de visión. El repositorio cuantizado no reentrena el modelo desde cero: parte de los pesos FP8 oficiales y aplica un pipeline de compresión en cuatro etapas. Primero, calibración exacta por experto (`imatrix[e]`) sobre un corpus de 1.536 fragmentos multilingües, de código y matemáticas (786.432 tokens). Segundo, PV-Tuning de paso 1, que refina las escalas `d` de superbloque en FP16 dentro de cada tensor de experto sin añadir bytes. Tercero, destilación de conocimiento (GKD) con el profesor FP8 verdadero sobre routers, expertos compartidos, puertas KDA, mHC y normas, durante 0,96 épocas. Cuarto, poda de expertos por saliencia de activaciones (REAP) para la variante Ultra, que elimina el 55 % de los expertos (128 de 288) y la ajusta para caber en 48 GiB de VRAM.

La variante XS conserva los 288 expertos y logra una compresión de 3,53× respecto al FP8 original con un incremento de perplejidad de +0,94 sobre wikitext-2. La variante Ultra, tras REAP y GKD, reduce el KLD ciego un 36,7 % y la PPL ciega un 45,6 % respecto a una versión REAP-128E sin destilar. El autor indica que la cuantización se realizó directamente desde los pesos FP8 oficiales, sin recuantizar desde GGUF de terceros.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat y endpoints compatibles.
- Razonamiento y matemáticas, respaldado por el corpus de calibración específico de matemáticas.
- Generación y comprensión de código, con PPL fuera de distribución medida sobre `llama-context.cpp`.
- Visión multimodal mediante el proyector `mmproj-GLM-5.3-Flash-bf16.gguf` (1,10 GiB), cargable junto al modelo.
- Soporte multilingüe derivado del corpus de calibración multilingüe (idiomas concretos no disponibles).
- Capacidad MoE con 288 expertos (o 128 en la variante podada) para enrutamiento eficiente.
- Compatibilidad con llama.cpp y endpoints compatibles; no se documenta tool calling ni function calling de forma explícita.
- No se documenta modo de razonamiento extendido ni etiquetas think en la información disponible.

## Casos de uso

- Despliegue local de un MoE de gran tamaño en 2× RTX 3090: la variante Ultra-128E-3090-PV ocupa el 100 % de la VRAM (23.769 MiB y 23.999 MiB por GPU) junto con el proyector de visión y caché KV de 8K, lo que permite ejecutar el modelo sin offload a CPU en estaciones de trabajo de consumo.
- Asistente conversacional con contexto largo: el ejemplo de uso con `-c 32768` y caché KV cuantizada a Q8_0 permite gestionar diálogos multi-turno extensos en una sola GPU de 96 GB con la variante XS.
- Análisis de documentos con imágenes: la carga simultánea del `mmproj` BF16 habilita tareas de descripción de imágenes, extracción de información de capturas o lectura de diagramas dentro del mismo pipeline de llama.cpp.
- Generación de código en entornos con restricciones de VRAM: la variante Ultra mantiene una PPL de código fuera de distribución de 3,4302, adecuada para autocompletado y revisión de código en hardware de 48 GiB.
- Investigación sobre cuantización y destilación: el repositorio publica métricas de KLD, Top-1 y Top-5 frente al profesor FP8, lo que lo convierte en un banco de pruebas para estudiar el efecto de PV-Tuning, GKD y REAP en modelos MoE.
- Servicio de inferencia en una GPU profesional de 96 GB: la variante XS ofrece 73,4 t/s de generación y 238,6 t/s de procesamiento de prompt en una RTX PRO 6000 Blackwell, apta para cargas de producción moderadas con licencia MIT.
- Evaluación comparativa de fidelidad: los datos de perplejidad ciega sobre wikitext-2 permiten a un equipo decidir entre calidad máxima (XS) y eficiencia de VRAM (Ultra) con cifras concretas.

## Benchmarks y rendimiento

| Modelo | Tamano | Expertos | KLD ciego (100ch) | Top-1 | Top-5 | PPL ciega | PPL codigo C++ OOD | PPL wikitext-2 5ch | Velocidad (RTX PRO 6000) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Kurhah-XS-288E-PV | 86,62 GiB | 288/288 | 0,4378 | 75,14 % | 94,92 % | 5,2271 | 2,4384 | 2,4742 | 73,4 t/s gen · 238,6 t/s pp |
| Kurhah-Ultra-128E-3090-PV | 43,45 GiB | 128/288 (REAP-55 %) | 0,8556 | 65,63 % | 89,07 % | 8,1990 | 3,4302 | 5,7039 | 74,0 t/s gen · 247,5 t/s pp |
| Profesor FP8 oficial | 305,8 GiB | 288/288 | referencia | — | — | 4,2829 | — | — | — |

Medición en vivo de la variante Ultra en 2× RTX 3090 (48 GiB, Flash Attention activado, caché KV Q8_0 de 8K, 100 % VRAM):

| Métrica | Valor medido |
|---|---|
| VRAM usada (GPU 0 / GPU 1) | 23.769 MiB / 23.999 MiB |
| Velocidad de generación | 33,3 tok/s de media (33,4 tok/s pico) |
| Procesamiento de prompt | 82,4 tok/s de media (120,6 tok/s pico) |
| Tiempo de carga | 20 s |
| Temperatura y potencia | 48–51 °C a 110–120 W por tarjeta |

## Requisitos de hardware

- Variante XS (86,62 GiB): requiere una GPU de 96 GB (RTX PRO 6000, H100 o superior) o Mac Studio de 128 GB o más para caber al 100 % en VRAM; también admite modo híbrido VRAM+RAM rápida.
- Variante Ultra (43,45 GiB): diseñada para 2× RTX 3090 o 2× RTX 4090 con 48 GiB de VRAM, incluyendo el proyector de visión de 1,10 GiB y la caché KV; verificado sin offload a CPU.
- Proyector de visión: 1,10 GiB adicionales en BF16, cargables simultáneamente con cualquiera de las dos variantes.
- Despliegue: llama.cpp (`llama-cli`), con soporte de `-ngl 99`, `-fa on` y caché KV cuantizada `-ctk q8_0 -ctv q8_0`; no se documentan opciones para vLLM, TGI u Ollama.
- Rendimiento observado: 73,4 t/s de generación y 238,6 t/s de prompt en RTX PRO 6000 Blackwell; 33,3 t/s de generación y 82,4 t/s de prompt en 2× RTX 3090.
- Tiempo de carga medido: 20 s en la configuración de 2× RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Kurhah (XS) | 144,2 B (288 expertos) | no disponible | MIT | GGUF | Hugging Face |
| GLM-5.3-Flash-Kurhah (Ultra) | 144,2 B (128 expertos tras REAP) | no disponible | MIT | GGUF | Hugging Face |
| zai-org/GLM-5.3-Flash (base) | 144,2 B (288 expertos) | no disponible | no disponible | FP8 / safetensors | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de terceros en la información proporcionada, por lo que la comparación se limita a las variantes del propio repositorio y al modelo base.

## Limitaciones y advertencias

- La variante Ultra pierde calidad de forma medible: su KLD ciego (0,8556) casi duplica el de la variante XS (0,4378) y su PPL ciega (8,1990) es un 57 % superior, por lo que no es adecuada para tareas que exijan máxima fidelidad.
- La variante XS incrementa la perplejidad en +0,94 respecto al profesor FP8 oficial (5,2271 frente a 4,2829), lo que implica una degradación no nula incluso en el nivel de mayor calidad.
- Los benchmarks publicados proceden del propio autor del repositorio y se miden sobre 100 fragmentos de wikitext-2; no hay validación independiente disponible.
- No se documentan sesgos conocidos, comportamiento en idiomas específicos ni tasas de alucinación; los idiomas soportados figuran como no disponibles.
- La licencia MIT del repositorio no sustituye a las condiciones del modelo base zai-org/GLM-5.3-Flash, que no se detallan en la información disponible; conviene verificarlas antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia comunitaria de uso en producción.
- El soporte de tool calling, agentes y modo de razonamiento extendido no está documentado; no debe asumirse su disponibilidad.
- La longitud de contexto oficial no se especifica; el valor de 32.768 tokens aparece solo como ejemplo de comando y no como límite certificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RTorney/GLM-5.3-Flash-Kurhah-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
