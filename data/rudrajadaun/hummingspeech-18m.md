# rudrajadaun/HummingSpeech-18M

## Resumen
HummingSpeech-18M es un motor de síntesis de voz (text-to-speech) neuronal multi-locutor a 24 kHz desarrollado por rudrajadaun, entrenado íntegramente desde inicialización aleatoria sobre 16,4 horas del corpus LibriTTS-R. El modelo combina un modelo acústico basado en Optimal-Transport Conditional Flow Matching (OT-CFM) de 12,6 millones de parámetros con un vocoder Fourier-domain VocosLite de 7,8 millones de parámetros, sumando 21.449.585 parámetros totales según los metadatos del Hub.

Su relevancia radica en el enfoque "CPU-first": exportado a ONNX en precisión FP16 (41,94 MB) o INT8-hybrid (23,31 MB), alcanza un RTF de 0,0425 en 4 hilos de CPU (23,5× tiempo real) manteniendo un UTMOS22 de 4,11 en utterances no vistas de LibriTTS test-clean. Esto lo posiciona como una alternativa ligera y totalmente offline frente a APIs de TTS en la nube o checkpoints de cientos de megabytes, adecuada para despliegues en edge y entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico OT-CFM (encoder de fonemas, predictor de duración, decoder flow matching) + vocoder VocosLite Fourier-domain |
| Parametros totales | 21.449.585 (12,6M acústico + 7,8M vocoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | FP16, INT8-hybrid |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (grafo fusionado en dos etapas: encoder + synth) |

## Arquitectura y entrenamiento
El modelo se compone de dos módulos entrenados desde cero (zero pretrained weights) sobre 16,4 horas de LibriTTS-R en una única GPU NVIDIA L4. El componente acústico OT-CFM (12,6M parámetros) integra un encoder de fonemas, un predictor de duración y un decoder de Optimal-Transport Conditional Flow Matching, entrenado sobre 64 locutores de LibriTTS-R y 7 modos de entrega limpios (neutral, happy, sad, angry, surprised, calm, excited).

El vocoder VocosLite (7,8M parámetros) opera en dominio de Fourier adaptado directamente a las predicciones mel acústicas, generando audio nativo a 24 kHz sin convoluciones transpuestas pesadas. La exportación a ONNX Runtime fusiona el pipeline en dos grafos (encoder y synth) optimizados para ejecución en CPU, con variantes FP16 e INT8-hybrid. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de alineación adicionales.

## Capacidades
- Síntesis de voz multi-locutor a 24 kHz nativa con 64 locutores de LibriTTS-R más voces adicionales listas para producción.
- Siete modos de entrega expresiva: neutral, happy, sad, angry, surprised, calm y excited.
- Control de prosodia mediante parámetros de inferencia (cfg, temperature) y pasos de muestreo (24-step Midpoint en los ejemplos).
- Ejecución completamente offline en CPU sin dependencia de APIs en la nube.
- Inferencia en tiempo real en hardware de consumo: 23,5× tiempo real en 4 hilos de CPU (FP16) y 9,9× en un solo hilo.
- Soporte de cuantización INT8-hybrid para despliegue en edge con bundle de 23,31 MB.
- No soporta tool calling, agentes, visión ni otras modalidades; es exclusivamente un modelo text-to-speech en inglés.

## Casos de uso
- Asistentes de voz embebidos en dispositivos edge: el bundle INT8 de 23,31 MB y el RTF de 0,0563 en 4 hilos de CPU permiten síntesis en tiempo real en Raspberry Pi o dispositivos IoT sin GPU.
- Lectura de contenidos y accesibilidad: narración de artículos, correos o interfaces con 64 voces seleccionables y modos expresivos para adaptar el tono al contexto.
- Sistemas de megafonía y avisos automatizados: generación de anuncios en inglés con latencia baja en servidores sin acelerador, usando el modo neutral o calm según el caso.
- Prototipado de productos de voz sin coste de API: sustitución de servicios cloud de TTS en fases de desarrollo gracias a la licencia Apache 2.0 y la ausencia de dependencias externas.
- Generación de audiolibros y contenido narrado: la calidad UTMOS22 de 4,11 en test-clean y el soporte de 24 kHz nativo permiten producir narraciones de calidad aceptable para publicación amateur.
- Integración en pipelines de CI/CD para pruebas de voz: el modelo puede ejecutarse en runners de CPU para validar flujos de audio sintético sin aprovisionar GPU.
- Sistemas de respuesta vocal en kioscos o terminales: inferencia local con 9,9× tiempo real en un solo hilo facilita despliegues en hardware modesto con un único núcleo disponible.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) sobre 200 utterances no vistas (LibriTTS-R test-clean + EdgeHard):

| Modelo | Precisión | Tamano bundle | CPU RTF (4 hilos) | Velocidad vs RT | UTMOS22 test-clean | WER test-clean | UTMOS22 overall | WER overall | CER overall |
|---|---|---|---|---|---|---|---|---|---|
| HummingSpeech-18M | FP16 ONNX | 41,94 MB | 0,0425 | 23,5× | 4,1109 | 4,30% | 4,0778 | 7,61% | 4,15% |
| HummingSpeech-18M | INT8-Hybrid | 23,31 MB | 0,0563 | 17,8× | 4,0836 | 4,73% | 4,0353 | 7,73% | 4,29% |
| KittenTTS Nano 0.8 | FP32 | 57,26 MB | 0,0822 | 12,2× | 4,2754 | 2,05% | 4,2581 | 5,31% | 2,12% |
| KittenTTS Nano 0.8 | INT8 | 26,37 MB | 0,1049 | 9,5× | 4,1765 | 2,05% | 4,1625 | 5,12% | 2,04% |

En el subconjunto LibriTTS-R test-clean (100 utterances no vistas), HummingSpeech-18M FP16 obtiene UTMOS22 4,1109, WER 4,30% y CER 1,69%; en INT8-hybrid, UTMOS22 4,0836, WER 4,73% y CER 2,00%. El modelo prioriza velocidad y tamaño sobre precisión de transcripción frente a KittenTTS Nano 0.8, que obtiene mejor WER y UTMOS22 pero con mayor huella y menor throughput.

## Requisitos de hardware
- VRAM estimada: no aplica en despliegue CPU; el modelo está diseñado para ejecución en CPU. En caso de ejecutarse en GPU, el bundle FP16 de 41,94 MB ocupa menos de 100 MB de memoria.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizó en una NVIDIA L4, pero la inferencia está optimizada para CPU.
- Cabe en cualquier hardware de consumo: desde Raspberry Pi hasta portátiles sin GPU dedicada, gracias al bundle INT8 de 23,31 MB.
- Opciones de despliegue: ONNX Runtime (librería declarada), con grafos fusionados encoder + synth; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- Latencia y throughput: RTF 0,0425 en 4 hilos de CPU (FP16, 23,5× tiempo real) y RTF 0,0563 en INT8-hybrid (17,8× tiempo real); 9,9× tiempo real en un solo hilo de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (UTMOS22 test-clean) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HummingSpeech-18M | 21,45M | No aplica (TTS) | 4,1109 (FP16) / 4,0836 (INT8) | Apache 2.0 | Hugging Face, ONNX |
| KittenTTS Nano 0.8 | No disponible | No aplica (TTS) | 4,2754 (FP32) / 4,1765 (INT8) | No disponible | No disponible |
| Otros modelos TTS multi-locutor | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa directa disponible en la información proporcionada es con KittenTTS Nano 0.8: HummingSpeech-18M es más rápido (RTF 0,0425 frente a 0,0822 en FP32) y más compacto (41,94 MB frente a 57,26 MB), pero KittenTTS Nano 0.8 obtiene mejor UTMOS22 (4,28 frente a 4,11) y mejor WER (2,05% frente a 4,30%) en test-clean.

## Limitaciones y advertencias
- Entrenado exclusivamente en inglés; no soporta otros idiomas.
- Entrenado sobre solo 16,4 horas de LibriTTS-R, lo que limita la cobertura de acentos, estilos y condiciones acústicas fuera del dominio del corpus.
- WER y CER superiores a los de KittenTTS Nano 0.8 indican mayor riesgo de errores de pronunciación o inteligibilidad en utterances difíciles.
- Los benchmarks son declarados por el autor y no están verificados (verified: false en todos los resultados).
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de validación comunitaria.
- No dispone de mecanismos de control de contenido ni filtros de seguridad documentados; en producción habrá que añadir capas de moderación si el texto de entrada es generado por usuarios.
- Al ser un modelo TTS puro, no ofrece razonamiento, tool calling ni comprensión de contexto; cualquier flujo conversacional debe orquestarse con un LLM externo.

## Enlaces
- Hugging Face: https://huggingface.co/rudrajadaun/HummingSpeech-18M
- GitHub del autor (código, entrenamiento y consola de 64 voces): https://github.com/RudraJadaun1
- Repositorio del proyecto en GitHub: RudraJadaun1/HummingSpeech-18M
- Dataset de entrenamiento: openslr/libritts_r (LibriTTS-R)
