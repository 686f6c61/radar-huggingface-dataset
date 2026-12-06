# XformAI-india/SYSPIN-voices-xrt

## Resumen

SYSPIN-voices-xrt es una colección de paquetes de síntesis de voz (text-to-speech) derivados de los modelos VITS del proyecto SYSPIN del laboratorio SPIRE del IISc (Indian Institute of Science). El repositorio, publicado por XformAI-india, no entrena modelos nuevos: reempaqueta y cuantiza los checkpoints originales `SYSPIN/vits_<Language>_<Male|Female>` en un formato propietario con extensión `.xrt`, ofreciendo seis anchos de bits (16, 8, 6, 5, 4 y 3) para tres idiomas: hindi, inglés y guyaratí.

El interés del paquete radica en la compresión agresiva: los pesos de 16 bits ocupan 57,1 MB por voz y las versiones de 3 bits bajan a 35,6 MB, manteniendo según el autor una inteligibilidad comparable en la mayoría de los casos y duplicando aproximadamente la velocidad de reproducción en un teléfono Dimensity 1200. Cada variante se ha evaluado con reconocedores automáticos (hindi y guyaratí nativos, Whisper tiny para inglés) sobre un conjunto reducido de frases, y se documenta la deriva espectral respecto al original de 16 bits.

Es relevante para quienes necesitan TTS ligero en dispositivos de gama baja o entornos con restricciones de memoria, aunque el formato `.xrt` no es estándar y exige el runtime de XformAI, lo que limita su portabilidad frente a GGUF u ONNX. La licencia del repositorio es MIT, pero los pesos subyacentes conservan la licencia de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS), heredada de los checkpoints SYSPIN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits en formato `.xrt` |
| Idiomas soportados | hindi, inglés, guyaratí |
| Licencia | MIT (repositorio); pesos base bajo la licencia de SYSPIN |
| Formato de pesos | `.xrt` (formato propietario de XformAI) |

## Arquitectura y entrenamiento

Los modelos subyacentes son VITS, una arquitectura end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado conjuntamente, con alineamiento monotónico aprendido. Esta ficha no documenta el entrenamiento original: los checkpoints provienen de SYSPIN (SPIRE Lab, IISc) y el autor del repositorio solo realiza conversión de formato y cuantización.

La innovación del paquete es el proceso de cuantización: los packs de 8 bits se generaron el 2026-12-05 a partir de los checkpoints originales, y los de 6, 5, 4 y 3 bits a partir de los valores de los packs de 16 bits. La evaluación se realizó con reconocedores automáticos sobre cuatro frases en un portátil y una en un teléfono Dimensity 1200, midiendo palabras transcritas de forma distinta y la divergencia espectral media respecto al pack de 16 bits.

## Capacidades

- Síntesis de voz (text-to-speech) en hindi, inglés y guyaratí, con voces masculinas y femeninas para cada idioma.
- Seis niveles de compresión por voz, desde 16 bits (57,1 MB) hasta 3 bits (35,6 MB).
- Reproducción acelerada en móvil: entre 1,3 y 2,2 veces más rápida que la velocidad de reproducción en un Dimensity 1200.
- Inteligibilidad preservada en la mayoría de configuraciones: en el pack de 8 bits las palabras transcritas de forma distinta coinciden o mejoran respecto al de 16 bits en casi todas las voces.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de los modelos de lenguaje: es exclusivamente un modelo TTS.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Lectura de noticias o artículos en hindi, inglés o guyaratí en aplicaciones móviles de gama baja: los packs de 4 o 3 bits caben en menos de 40 MB y se reproducen a velocidad duplicada en un Dimensity 1200, lo que permite síntesis casi en tiempo real sin GPU dedicada.
- Asistentes de voz embebidos en dispositivos IoT o wearables: el pack de 8 bits (42,8 MB) mantiene la inteligibilidad del de 16 bits y reduce el espacio de almacenamiento un 25 %, adecuado para firmware con memoria flash limitada.
- Accesibilidad para personas con discapacidad visual en entornos con conectividad intermitente: el modelo se ejecuta localmente y no requiere servicios en la nube, con voces en tres idiomas del subcontinente indio.
- Locución automatizada de contenido educativo o administrativo en hindi y guyaratí: los packs de 16 bits ofrecen la máxima fidelidad espectral y son la referencia para comparar el resto de anchos.
- Pruebas de concepto de TTS multilingüe en investigación: el repositorio documenta métricas de inteligibilidad y deriva espectral por voz y ancho de bits, lo que facilita estudios comparativos de cuantización en modelos VITS.
- Integración en sistemas de anuncios públicos o señalización: la velocidad de reproducción en teléfono (hasta 2,2 veces) permite generar avisos hablados con latencia baja en hardware modesto.

## Benchmarks y rendimiento

Los datos publicados por el autor no son benchmarks estándar (MMLU, HumanEval, GSM8K), sino métricas de inteligibilidad y fidelidad espectral por voz y ancho de bits. Se resumen a continuación los valores representativos; el resto figura en la tabla completa de la model card.

| Voz | Bits | Tamano | Palabras distintas (portatil) | Palabras distintas (telefono) | Deriva espectral | Velocidad en telefono |
|---|---|---|---|---|---|---|
| Hindi, hombre | 16 | 57,1 MB | 3 de 29 | 1 de 11 | referencia | 1,5x |
| Hindi, hombre | 8 | 42,8 MB | 3 de 29 | 1 de 11 | 0-0 % | 2,1x |
| Hindi, hombre | 4 | 37,4 MB | 3 de 29 | 1 de 11 | 7-8 % | 2,0x |
| Hindi, hombre | 3 | 35,6 MB | 4 de 29 | 1 de 11 | 27-30 % | 2,0x |
| Ingles, mujer | 16 | 57,1 MB | 1 de 42 | 0 de 13 | referencia | 1,3x |
| Ingles, mujer | 8 | 42,8 MB | 1 de 42 | 0 de 13 | 0-0 % | 2,0x |
| Ingles, mujer | 4 | 37,4 MB | 2 de 42 | 0 de 13 | 7-8 % | 1,9x |
| Ingles, mujer | 3 | 35,6 MB | 1 de 42 | 0 de 13 | 30-31 % | 1,9x |
| Gujarati, mujer | 16 | 57,1 MB | 3 de 29 | 1 de 11 | referencia | 1,4x |
| Gujarati, mujer | 8 | 42,8 MB | 3 de 29 | 1 de 11 | 0-1 % | 2,2x |
| Gujarati, mujer | 4 | 37,4 MB | 3 de 29 | 1 de 11 | 6-7 % | 2,0x |
| Gujarati, mujer | 3 | 35,6 MB | 3 de 29 | 1 de 11 | 25-26 % | 2,2x |

El autor advierte que el reconocedor comete errores propios, por lo que la fila de 16 bits de cada voz es el nivel de referencia con el que comparar las demás. La columna espectral muestra que a 3 bits la deriva supera el 25 % en todas las voces, y recomienda escuchar el pack antes de usarlo.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es lo bastante pequeño (35-57 MB por voz) para ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; el autor valida la reproducción en un portátil y en un teléfono Dimensity 1200, lo que sugiere ejecución en CPU o NPU móvil.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores con suficiente flash y RAM para el runtime `.xrt`.
- Opciones de despliegue: únicamente el runtime de XformAI compatible con el formato `.xrt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo TTS.
- Latencia y throughput: la velocidad de reproducción en el Dimensity 1200 oscila entre 1,3x y 2,2x la velocidad de reproducción según voz y ancho de bits; no se publican cifras de latencia absoluta ni de throughput en servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYSPIN-voices-xrt | no disponible (VITS) | hindi, inglés, guyaratí | `.xrt` propietario | MIT (repo); pesos base bajo licencia SYSPIN | Hugging Face |
| SYSPIN VITS original | no disponible (VITS) | hindi, inglés, guyaratí | checkpoints originales | licencia SYSPIN | Hugging Face (`SYSPIN/vits_*`) |
| Piper TTS | no disponible (VITS) | decenas de idiomas | ONNX | MIT | Hugging Face, GitHub |
| Coqui TTS (XTTS) | no disponible | multilingüe | PyTorch, ONNX | MPL-2.0 / Coqui | GitHub, Hugging Face |

La comparación directa con Piper o Coqui no está documentada en la información proporcionada; los datos de parámetros, contexto y rendimiento de esas alternativas no se detallan aquí. La diferencia principal de SYSPIN-voices-xrt frente a los checkpoints SYSPIN originales es la cuantización a seis anchos y el empaquetado en `.xrt`, que reduce el tamaño hasta un 38 % y acelera la reproducción en móvil, a costa de depender de un runtime no estándar.

## Limitaciones y advertencias

- El formato `.xrt` es propietario y no estándar; sin el runtime de XformAI los pesos no son utilizables, lo que dificulta la portabilidad y la auditoría.
- Los packs de 3 bits presentan una deriva espectral del 25-32 % respecto al original y el autor recomienda escucharlos antes de usarlos; no son aptos para producción sin validación auditiva.
- La evaluación se basa en cuatro frases en portátil y una en teléfono, con reconocedores automáticos que cometen errores propios; la muestra es demasiado pequeña para conclusiones robustas.
- No se documentan sesgos de género, acento o dialecto en las voces; las voces se limitan a masculino y femenino estándar por idioma.
- Riesgo de alucinación no aplica en el sentido de los LLM, pero sí de prosodia o pronunciación incorrecta en palabras fuera del dominio de entrenamiento.
- La licencia MIT del repositorio no cubre necesariamente los pesos base: el autor indica que los pesos son de los modelos base y quedan bajo su licencia, que debe verificarse en `SYSPIN/vits_*` antes de uso comercial.
- No hay soporte declarado para otros idiomas distintos del hindi, inglés y guyaratí, ni para voces adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas listados en los metadatos de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XformAI-india/SYSPIN-voices-xrt
- Modelos base SYSPIN (referencia en la model card): https://huggingface.co/SYSPIN
- Laboratorio SPIRE, IISc (origen de SYSPIN): no disponible en la información proporcionada
- Documentación del formato `.xrt` y runtime de XformAI: no disponible en la información proporcionada
- Paper de VITS: no disponible en la información proporcionada
