# suriem-apps/gemma-4-E4B-it-qat-litertlm

## Resumen

Gemma 4 E4B QAT (int4) en formato LiteRT-LM es una conversión independiente del modelo Gemma 4 E4B de Google DeepMind, realizada por Suriem Apps a partir de los pesos con entrenamiento consciente de cuantización (QAT) publicados por Google en `google/gemma-4-E4B-it-qat-q4_0-unquantized`. El modelo original está pensado para ejecución en dispositivo (on-device), con especial orientación a Android, y esta versión lo empaqueta en el formato `.litertlm` que consumen las aplicaciones basadas en LiteRT-LM.

La conversión comprime el modelo de texto con el esquema `dynamic_wi4b32_afp32` (pesos de 4 bits en bloques de 32 con activaciones en fp32), el mismo esquema para el que Google entrenó los pesos QAT, lo que preserva mejor la calidad que una cuantización aplicada a posteriori. El archivo resultante ocupa aproximadamente 4,7 GB e incluye visión y audio en int8, cargados de forma perezosa solo cuando se usan. No incluye el rascunhador MTP (multi-token prediction) para decodificación especulativa.

Su relevancia radica en que permite desplegar un modelo multimodal de la familia Gemma 4 en hardware móvil de gama alta con un consumo de memoria de aproximadamente 1,6 GB en modo solo texto, manteniendo una velocidad de generación de 11,2 tok/s en un Snapdragon 8+ Gen 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B; detalles de arquitectura no especificados en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 con bloques de 32 (`dynamic_wi4b32_afp32`) para texto; int8 para visión y audio |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); tamano del archivo ~4,7 GB |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Gemma 4 E4B en la información proporcionada (tipo de transformer, número de capas, mecanismos de atención, etc.). Lo que sí se documenta es el proceso de cuantización: Google entrenó los pesos con conciencia de cuantización (QAT) para compresión en 4 bits con bloques de 32, y esta conversión aplica exactamente ese esquema (`dynamic_wi4b32_afp32`) al modelo de texto.

La conversión se realizó con el conversor `litert-torch export_hf` (versión nightly de diciembre de 2026) usando la opción `--externalize_embedder`. Los módulos de visión y audio se incluyen cuantizados en int8 y se cargan de forma perezosa únicamente cuando se invocan. El archivo no incorpora el rascunhador MTP, por lo que no hay decodificación especulativa multi-token en esta versión. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en portugués e inglés.
- Capacidades multimodales: visión y audio incluidos en int8, cargados bajo demanda.
- Ejecución on-device en GPU o CPU mediante LiteRT-LM.
- Orientado a aplicaciones Android (por ejemplo, la app Suriem AI).
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso en la información proporcionada.
- No se documenta modo de razonamiento (thinking mode) en la información proporcionada.

## Casos de uso

- Asistente conversacional on-device en Android: el modelo puede ejecutarse localmente en un smartphone de gama alta (Snapdragon 8+ Gen 1) con ~1,6 GB de memoria en modo texto, gestionando conversaciones sin conexión a la nube.
- Generación de narrativas en portugués: en las pruebas del autor con la historia de los Tres Cerditos, la versión QAT mantuvo la estructura y los roles correctos con menos palabras deformadas, lo que la hace adecuada para generación de cuentos y contenido creativo en portugués.
- Descripción de imágenes en dispositivo: los módulos de visión en int8 permiten tareas de captioning o respuesta visual sin salir del teléfono, cargando el codificador visual solo cuando se necesita.
- Procesamiento de audio local: la inclusión de audio en int8 habilita transcripción o comprensión de audio en aplicaciones móviles con carga perezosa del módulo.
- Aplicaciones con requisitos de privacidad: al ejecutarse completamente en dispositivo, es adecuado para escenarios donde los datos no pueden salir del terminal (salud, finanzas personales, notas privadas).
- Integración en apps LiteRT-LM existentes: cualquier aplicación construida sobre LiteRT-LM (como Suriem AI) puede sustituir el archivo oficial por esta versión QAT sin cambios de código, con una ligera reducción de velocidad (11,2 frente a 13,4 tok/s) a cambio de mejor calidad en la salida.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia en un Lenovo Legion Y70 (Snapdragon 8+ Gen 1, GPU):

| Modelo | 1ª palabra | Generación |
|---|---|---|
| Gemma 4 E4B oficial (litert-community) | 0,8 s | 13,4 tok/s |
| Gemma 4 E4B QAT (este) | 0,8 s | 11,2 tok/s |

Memoria del app con el modelo cargado: ~1,6 GB (solo texto), prácticamente igual que el archivo oficial.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: ~1,6 GB en modo solo texto (medido en el app); el archivo completo ocupa ~4,7 GB en disco.
- Hardware de referencia: Lenovo Legion Y70 con Snapdragon 8+ Gen 1, ejecutando en GPU.
- Ejecución en GPU o CPU mediante LiteRT-LM.
- No se documenta compatibilidad con GPU de escritorio (A100, H100, RTX 4090) ni con runtimes de servidor (vLLM, llama.cpp, Ollama, TGI); el formato `.litertlm` está orientado a LiteRT-LM en dispositivo.
- Latencia y throughput medidos: 0,8 s hasta el primer token y 11,2 tok/s de generación en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Memoria (texto) | Velocidad (Snapdragon 8+ Gen 1) | Licencia |
|---|---|---|---|---|---|
| Gemma 4 E4B QAT (este) | `.litertlm` | int4 bloques de 32 (texto), int8 (visión/audio) | ~1,6 GB | 11,2 tok/s | Apache 2.0 |
| Gemma 4 E4B oficial (litert-community) | `.litertlm` | no disponible | ~1,6 GB | 13,4 tok/s | no disponible en la informacion proporcionada |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo se documentan portugués e inglés como idiomas soportados; el rendimiento en castellano no está verificado.
- La velocidad de generación es aproximadamente un 16 % inferior a la del archivo oficial (11,2 frente a 13,4 tok/s), como contrapartida a la mejor calidad de la cuantización QAT.
- El archivo no incluye el rascunhador MTP, por lo que no se beneficia de decodificación especulativa multi-token.
- Es una conversión independiente de Suriem Apps y no un producto oficial de Google; no hay garantía de soporte ni actualizaciones por parte del fabricante original.
- El formato `.litertlm` limita su uso a entornos LiteRT-LM (principalmente Android); no es directamente desplegable en vLLM, llama.cpp u otros runtimes de servidor.
- No se documentan sesgos conocidos ni tasas de alucinación en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Gemma 4 conviene verificar las condiciones de uso del modelo base de Google.

## Enlaces

- Hugging Face: https://huggingface.co/suriem-apps/gemma-4-E4B-it-qat-litertlm
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
