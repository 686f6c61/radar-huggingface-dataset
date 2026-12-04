# omko-ai/LFM2.5-8B-A1B-QNN

## Resumen

LFM2.5-8B-A1B-QNN es una compilación cuantizada del modelo LiquidAI/LFM2.5-8B-A1B, un transformer de tipo mezcla de expertos (MoE) con 8.000 millones de parámetros totales y 1.000 millones activos, desarrollado originalmente por Liquid AI. Esta versión concreta la publica omko-ai y está empaquetada para ejecutarse en la NPU Hexagon del SoC Qualcomm Snapdragon 8 Elite Gen 5 (SM8850), el chip que equipa teléfonos Android de gama alta como el Xiaomi 17 Ultra.

El problema que resuelve es la inferencia local de un modelo de 8B en un teléfono móvil con latencias utilizables. Frente a las compilaciones estándar de llama.cpp sobre la NPU (entre 50,3 y 67,2 tokens/s según cuantización), esta build HOQ-590 alcanza 103 tokens/s con un prompt de 512 tokens, es decir, aproximadamente 1,9 veces la velocidad de la referencia Q4_0. Lo consigue con un formato de pesos de baja precisión propio (HOQ) que reduce a 550 MB los pesos leídos por token generado, frente a 1.021 MB de Q4_0.

La relevancia actual es doble: por un lado demuestra que un MoE de 8B puede correr a más de 100 tokens/s en hardware móvil de consumo; por otro, introduce una cadena de herramientas propietaria (runtime omko y QAIRT de Qualcomm) que condiciona por completo el despliegue y limita el modelo al ecosistema Snapdragon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base LFM2.5-8B-A1B de Liquid AI); esta build es una compilacion QNN para NPU Hexagon |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | 1.000 millones (1B) |
| Longitud de contexto | 2.048 tokens (segun la model card de esta build) |
| Tipos de cuantizacion | HOQ-590 (build principal, 2,72 GB) y HOQ-650 (rama hoq-650, 3,22 GB); pesos de baja precision propios del formato HOQ |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt, it |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | Formato QNN/HOQ para NPU Hexagon; runtime QAIRT 2.50.40; tamano del repo 9,5 GB |
| Hardware objetivo | Snapdragon 8 Elite Gen 5 (SM8850), NPU Hexagon |
| Memoria en dispositivo | 2,8 GB de modelo; 4 GB libres necesarios; pico de 2,7 GB con prompt de 512 tokens y 256 generados |
| Runtime | omko 0.2.0 sobre QAIRT 2.50.40.260831 |

## Arquitectura y entrenamiento

El modelo base es LFM2.5-8B-A1B, un transformer con arquitectura de mezcla de expertos que activa 1.000 millones de parámetros por token sobre un total de 8.000 millones. La model card de esta compilación no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información corresponde a la model card del modelo original de Liquid AI y no se reproduce aquí. La innovación técnica de esta build no está en el entrenamiento sino en la compilación: omko-ai ha generado un grafo QNN optimizado para la NPU Hexagon y ha aplicado su propio esquema de cuantización de baja precisión (HOQ), con dos variantes que equilibran tamaño y fidelidad.

La variante HOQ-590 ocupa 2,72 GB y presenta una divergencia KL de 0,163 respecto al modelo original en BF16; la variante HOQ-650 ocupa 3,22 GB y reduce esa divergencia a 0,124, a costa de bajar de 103 a 94,9 tokens/s. El modelo original en BF16 pesa 16,9 GB, de modo que la compilación reduce el peso en disco aproximadamente un 84 %. La ejecución requiere el runtime omko y las librerías QAIRT de Qualcomm, que no se redistribuyen en el repositorio y deben descargarse por separado con una cuenta gratuita.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado text-generation.
- Razonamiento y respuesta en diez idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano, español, portugués e italiano.
- Ejecución local en el dispositivo sin conexión a red, al correr íntegramente sobre la NPU del teléfono.
- Generación a alta velocidad para un dispositivo móvil: 103 tokens/s con prompt de 512 tokens y 99,2 tokens/s con prompt de 1.024 tokens.
- Soporte de prompts de hasta 2.048 tokens de contexto en esta compilación.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido para esta build concreta.

## Casos de uso

- Asistente conversacional offline en el teléfono: el modelo corre en la NPU sin enviar datos a la nube, lo que permite un chatbot privado que responde a más de 100 tokens/s y mantiene conversaciones de varios turnos dentro de la ventana de 2.048 tokens.
- Traducción y reescritura multilingüe en dispositivo: con soporte para diez idiomas, sirve para traducir textos o correos localmente sin coste de API y sin exposición de contenido sensible.
- Autocompletado y asistencia de escritura en aplicaciones Android: la latencia de 9,72 ms por token con prompt de 512 tokens hace viable la generación incremental mientras el usuario escribe.
- Procesamiento de notas y documentos cortos: resúmenes, extracción de puntos clave o reformulación de textos de hasta unos 1.500 tokens de entrada, aprovechando el contexto de 2.048 tokens.
- Demostraciones y evaluación de hardware: útil para comparar el rendimiento de la NPU Hexagon frente a CPU o GPU en un mismo dispositivo, con cifras reproducibles de tokens/s y memoria pico.
- Prototipado de aplicaciones móviles de IA generativa: permite validar experiencias de usuario con un modelo de 8B real antes de invertir en infraestructura de servidor, usando el runtime omko y un teléfono de prueba.
- Investigación sobre cuantización de baja precisión: las dos variantes HOQ con sus divergencias KL publicadas (0,163 y 0,124) sirven como referencia para estudiar el compromiso entre tamaño, velocidad y fidelidad.

## Benchmarks y rendimiento

Los datos disponibles son de velocidad de generación y calidad de cuantización, no de benchmarks de conocimiento (MMLU, HumanEval, GSM8K). Se presentan tal cual los publica el autor:

| Build | Runtime | Tamano (GB) | Tokens/s (prompt 512) | ms/token (prompt 512) | Divergencia KL |
|---|---|---|---|---|---|
| omko HOQ-590 | omko | 2,72 | 103 | 9,72 | 0,163 |
| omko HOQ-650 | omko | 3,22 | 94,9 | 10,54 | 0,124 |
| RemySkye Q2_K_S | llama.cpp | 2,96 | 67,2 | 14,89 | no disponible |
| LiquidAI Q4_0 | llama.cpp | 4,83 | 54,3 | 18,41 | no disponible |
| RemySkye IQ2_XXS | llama.cpp | 2,32 | 50,3 | 19,87 | no disponible |
| Original BF16 | — | 16,9 | — | — | referencia |

Mediciones adicionales: primer token en 139 / 332 / 654 ms para prompts de 128 / 512 / 1.024 tokens (la referencia Q4_0 en NPU: 130 / 201 / 404 ms). En CPU con llama.cpp Q4_0 y 8 hilos, 45,6 tokens/s con contexto vacío. Todas las mediciones de NPU se hicieron en Xiaomi 17 Ultra con Android 16, generando 256 tokens tras el prompt.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Dispositivo: teléfono Android con Snapdragon 8 Elite Gen 5 (SM8850) y NPU Hexagon; probado en Xiaomi 17 Ultra con Android 16 (HyperOS 3.0.7.0).
- Memoria: 4 GB libres en el teléfono; pico de 2,7 GB con prompt de 512 tokens y 256 generados (3,2 GB en HOQ-650; 5,6 GB en Q4_0 sobre NPU).
- Almacenamiento: 2,8 GB para el modelo; el repositorio completo ocupa 9,5 GB.
- Software en el teléfono: depuración USB activada y runtime omko 0.2.0 instalado vía pipx.
- Software en el ordenador: `adb`, Python con pipx y huggingface_hub, y QAIRT 2.50.40.260831 descargado de Qualcomm (cuenta gratuita; no redistribuible).
- No cabe en GPU de consumo convencional mediante esta build: el formato HOQ/QNN está atado a la NPU Hexagon. Para ejecución en GPU o CPU habría que usar el modelo base con llama.cpp u otro runtime, con los requisitos habituales de un 8B (aproximadamente 5 GB en Q4 y 17 GB en BF16).
- Opciones de despliegue: únicamente el runtime omko sobre QAIRT en dispositivos SM8850 según la información disponible; no se documenta soporte para vLLM, TGI, Ollama ni llama.cpp en esta compilación.
- Throughput: 103 tokens/s (prompt 512), 107 tokens/s (prompt 128) y 99,2 tokens/s (prompt 1.024); latencia de 9,37 a 10,09 ms por token según longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad en NPU movil | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-QNN (HOQ-590) | 8B totales / 1B activos | 2.048 | 103 tok/s | LFM 1.0 | Hugging Face, runtime omko + QAIRT |
| LFM2.5-8B-A1B Q4_0 (llama.cpp) | 8B totales / 1B activos | no disponible en la informacion | 54,3 tok/s | LFM 1.0 | Hugging Face, llama.cpp |
| LFM2.5-8B-A1B Q2_K_S (RemySkye) | 8B totales / 1B activos | no disponible en la informacion | 67,2 tok/s | LFM 1.0 | Hugging Face, llama.cpp |
| LFM2.5-8B-A1B BF16 (original) | 8B totales / 1B activos | no disponible en la informacion | no aplica (16,9 GB) | LFM 1.0 | Hugging Face |

La comparación relevante es interna al mismo modelo base: la build HOQ-590 supera en velocidad a todas las alternativas llama.cpp sobre NPU con un tamaño intermedio entre IQ2_XXS y Q2_K_S, y con una fidelidad medida (KL 0,163) que las otras builds no publican. No se dispone de datos para comparar con otros modelos de 8B de otros fabricantes en el mismo hardware.

## Limitaciones y advertencias

- Contexto muy recortado: 2.048 tokens frente a ventanas mucho mayores habituales en modelos de este tamaño; no apta para documentos largos ni conversaciones extensas sin truncado.
- Dependencia total de hardware y software propietarios: solo funciona en Snapdragon 8 Elite Gen 5 con QAIRT 2.50.40 y el runtime omko; no hay ruta de despliegue en servidor, GPU de escritorio ni otros SoC.
- QAIRT no se redistribuye: hay que descargarlo de Qualcomm con cuenta, lo que añade fricción y condiciones de uso adicionales.
- Pérdida de calidad por cuantización: la variante rápida tiene divergencia KL de 0,163 frente al BF16; para tareas sensibles a la fidelidad conviene la rama HOQ-650 (KL 0,124) asumiendo menor velocidad.
- Sin datos publicados de benchmarks de conocimiento ni de seguridad; no se puede evaluar su rendimiento en MMLU, código o matemáticas a partir de la información disponible.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la cuantización agresiva y no cuantificado en la model card.
- Licencia LFM Open License v1.0: conviene revisar sus términos antes de uso comercial; la model card no detalla restricciones concretas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la build se describe como trabajo en progreso (el tiempo hasta el primer token es peor que la referencia Q4_0: 139-654 ms frente a 130-404 ms).
- Idiomas declarados sin evaluación publicada por idioma; el rendimiento en español, árabe o coreano no está cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/omko-ai/LFM2.5-8B-A1B-QNN
- Rama HOQ-650: https://huggingface.co/omko-ai/LFM2.5-8B-A1B-QNN/tree/hoq-650
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Qualcomm Software Center (QAIRT): https://softwarecenter.qualcomm.com/
- Licencia: LICENSE dentro del repositorio de Hugging Face
