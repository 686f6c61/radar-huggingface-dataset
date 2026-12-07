# WaveCut/Qwen3.6-35B-A3B-NVFP4-NInfer-v3

## Resumen

Qwen3.6-35B-A3B-NVFP4-NInfer-v3 es un artefacto de cuantización empaquetado en el formato propietario `.ninfer` (v3) del motor de inferencia NInfer, elaborado por el usuario WaveCut a partir del modelo base Qwen/Qwen3.6-35B-A3B. No se trata de un modelo entrenado desde cero, sino de una conversión de precisión reducida: los bancos de expertos enrutados y compartidos provienen del checkpoint NVFP4 de RedHatAI, mientras que las proyecciones de atención, las capas GDN, la cabeza de salida y la torre de visión se cuantizan a Q8/Q6/Q4 desde el modelo BF16 original.

El modelo subyacente es un transformer híbrido de tipo MoE con 35 000 millones de parámetros totales y 3 000 millones activos por token, que combina 10 capas de atención clásica con 30 capas de atención lineal GDN (Gated DeltaNet). Incorpora además una cabeza MTP (multi-token prediction) y un drafter DFlash2 de decodificación especulativa, lo que permite generar varios tokens por paso. La ventana de contexto alcanza los 262 144 tokens y el pipeline declarado es image-text-to-text, es decir, admite entrada de imagen y texto.

Su relevancia es fundamentalmente de infraestructura: demuestra cómo ejecutar un MoE de 35B con contexto completo de 256K y visión en una única GPU consumer Blackwell (RTX 5090 o RTX PRO 6000), aprovechando los tensor cores FP4 de la arquitectura sm_120a. El artefacto ocupa 21,04 GiB en disco y, según el autor, deja 7,4 GiB libres en una RTX 5090 tras cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 10 capas de atención + 30 capas GDN (atención lineal), con cabeza MTP y drafter DFlash2 |
| Parametros totales | 35 000 millones (aproximado, según nomenclatura del modelo base) |
| Parametros activos | 3 000 millones (aproximado, según nomenclatura del modelo base) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | NVFP4 (expertos, W4A4), Q8 (atención, GDN, token table, cabeza MTP), Q6 (output head, patch embedding), Q4 (cabeza de propuesta, torre de visión), BF16 (router, normas, convolución), FP32 (A_log, dt_bias) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (fichero único de 22 586 296 580 bytes; 21,04 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura híbrida: 40 capas en total, de las cuales 10 usan atención estándar y 30 usan GDN, una variante de atención lineal con estado recurrente. La capa MoE contiene 256 expertos enrutados por capa más un experto compartido, y el enrutamiento se calcula en BF16. Se añade una cabeza MTP que permite predecir varios tokens futuros, y el artefacto incluye el drafter DFlash2 de incoai, compuesto por seis capas de ventana deslizante de anchura 2 048 que proponen tokens a partir de los estados ocultos del modelo principal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base, que no se ha proporcionado. La innovación técnica de este artefacto es la conversión: los expertos se copian sin recuantizar desde el checkpoint NVFP4 de RedHatAI (códigos FP4 con escala FP8 por cada 16 pesos y un divisor FP32 por matriz apilada), y el resto de componentes se cuantizan por grupos (Q8 en grupos de 32, Q6 en grupos de 64). La decodificación especulativa combina MTP con DFlash2 y una cabeza de propuesta Q4 limitada a los 131 072 tokens más frecuentes del ranking de NInfer.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de hasta 262 144 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión cuantizada a Q4/Q5 y merger Q8.
- Decodificación especulativa mediante MTP y drafter DFlash2, con hasta 3 tokens de borrador por paso (`--draft-tokens 3`).
- Servidor compatible con las APIs de OpenAI y Anthropic en `http://localhost:8080/v1`, lo que habilita tool calling y function calling a través de esas interfaces.
- Soporte de plantilla de chat fijada `qwen3_6.jinja`, presumiblemente con etiquetas think para modos de razonamiento, aunque la model card no lo detalla.
- Capacidades multilingües: no disponible.
- Capacidades de código, matemáticas o agentes: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue local de un MoE de 35B en una RTX 5090: el artefacto cabe en 21,04 GiB y deja 7,4 GiB libres, por lo que permite servir el modelo con contexto completo de 256K en una estación de trabajo con una sola GPU consumer Blackwell.
- Procesamiento de documentos largos con imagen: gracias a la ventana de 262 144 tokens y a la torre de visión, se pueden analizar informes escaneados, contratos o manuales técnicos que combinen texto extenso y figuras en una sola petición.
- Asistentes de código en IDE: la API compatible con OpenAI permite conectarlo a extensiones tipo Continue o Cline; la decodificación especulativa reduce la latencia en generación de parches y autocompletado.
- Automatización de agentes con tool calling: al exponer endpoints compatibles con Anthropic y OpenAI, se integra en frameworks como LangChain o LlamaIndex para orquestar llamadas a herramientas y razonamiento multi-paso.
- Análisis de imágenes en pipelines de datos: la entrada image-text-to-text permite clasificar, describir o extraer información de capturas, diagramas y fotografías dentro de flujos ETL.
- Investigación en cuantización e inferencia: sirve como banco de pruebas reproducible para medir el impacto de NVFP4 W4A4 en calidad y throughput frente al checkpoint BF16, con informe de conversión y `SHA256SUMS` incluidos.
- Servicio de chat interno con contexto largo: la ventana de 256K y el soporte de plantilla Qwen permiten mantener conversaciones con historial extenso sin truncamiento agresivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos operativos: arranque en 17 segundos en una RTX 5090 y 7,4 GiB de VRAM libre tras la carga con contexto completo, MTP y visión.

## Requisitos de hardware

- VRAM estimada: 21,04 GiB para el fichero completo; 19,13 GiB de pesos de texto residentes sin visión ni drafters. El autor reporta 7,4 GiB libres en una RTX 5090, lo que implica un consumo aproximado de 24,6 GiB sobre los 32 GiB de la tarjeta.
- GPU compatibles: exclusivamente arquitectura Blackwell sm_120a, es decir, RTX 50 series (RTX 5090, 5080, etc.) y RTX PRO 6000 Blackwell. Las builds `sm_80`, `sm_86` y `sm_89` rechazan los bancos NVFP4.
- Cabe en GPU consumer: sí, en RTX 5090 y en el resto de la familia RTX 50 con VRAM suficiente; no en generaciones anteriores.
- Software: driver NVIDIA de la rama CUDA 13 (580 o superior), NVIDIA Container Toolkit, build `120a` de NInfer-all desde el commit `a00d1636` o posterior, CUDA 13.1 o superior para compilar.
- Opciones de despliegue: imagen Docker `ghcr.io/iamwavecut/ninfer-all` o binario `ninfer-serve` compilado con `CMAKE_CUDA_ARCHITECTURES=120a`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.ninfer`.
- Latencia y throughput: no disponibles; solo se conoce el tiempo de arranque de 17 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| WaveCut/Qwen3.6-35B-A3B-NVFP4-NInfer-v3 | 35B totales / 3B activos | 262 144 | NVFP4 + Q8/Q6/Q4 | Apache 2.0 | Solo Blackwell sm_120a |
| RedHatAI/Qwen3.6-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | GPU con soporte FP4 |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B totales / 3B activos | 262 144 (según artefacto) | BF16 | Apache 2.0 | Amplio soporte de GPU |
| incoai/Qwen3.6-35B-A3B-DFlash2 | drafter de 690 772 992 bytes | no disponible | no disponible | Apache 2.0 | no disponible |

La diferencia clave frente al checkpoint de RedHatAI es el empaquetado: NInfer v3 integra en un solo fichero el modelo cuantizado, la torre de visión, la cabeza MTP, el drafter DFlash2 y la cabeza de propuesta, con un motor que sirve APIs OpenAI y Anthropic. Frente al BF16, reduce el peso a 21,04 GiB pero restringe el hardware a Blackwell.

## Limitaciones y advertencias

- Compatibilidad de hardware extremadamente restringida: solo GPUs sm_120a (RTX 50 series y RTX PRO 6000 Blackwell); no funciona en A100, H100, RTX 4090 ni generaciones anteriores.
- Dependencia de un motor propietario: el formato `.ninfer` y el servidor NInfer-all no son estándar; no se puede cargar en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y crea riesgo de dependencia del proyecto.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial, pero conviene verificar las licencias de los componentes de terceros (checkpoint NVFP4 de RedHatAI y drafter de incoai) antes de producción.
- Idiomas soportados no documentados en la información disponible.
- No hay benchmarks publicados de calidad tras la cuantización NVFP4/Q8/Q6/Q4; el impacto en precisión de las capas de visión y de la cabeza de propuesta es desconocido.
- Riesgo de alucinación y sesgos: no disponible, al no haberse publicado evaluaciones del modelo base en la información proporcionada.
- El autor solicita patrocinio para costear las GPU del proyecto, lo que indica un mantenimiento dependiente de financiación externa y un riesgo de continuidad.
- La cuantización de la cabeza de propuesta a Q4 limitada a 131 072 tokens puede degradar la decodificación especulativa en dominios con vocabulario poco frecuente.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Qwen3.6-35B-A3B-NVFP4-NInfer-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Checkpoint NVFP4 de origen: https://huggingface.co/RedHatAI/Qwen3.6-35B-A3B-NVFP4
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de la build `120a`: https://github.com/iamwavecut/ninfer-all/commit/a00d1636
- Instrucciones Docker: https://github.com/iamwavecut/ninfer-all#docker
- Instrucciones de compilación: https://github.com/iamwavecut/ninfer-all#building
- Contacto del autor: https://selit.ski/#contact
