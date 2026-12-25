# nhathao-tran/VN-Medical-Speech-Recognition-ONNX

## Resumen

VN-Medical-Speech-Recognition-ONNX es un modelo de reconocimiento automatico del habla (ASR) en vietnamita especializado en terminologia medica, publicado por nhathao-tran. Se obtiene mediante ajuste fino de Cohere Transcribe 2.0 Nano (450 millones de parametros) sobre el conjunto de datos ViMedCSS, un corpus de medicina hablada en vietnamita con cambio de codigo hacia nombres de farmacos, bacterias y enzimas en ingles.

El modelo se distribuye en formato ONNX cuantizado a 4 bits por el autor, con dos variantes: `q4f16` (371 MB, pensada para WebGPU) y `q4` (543 MB, para CPU). El paquete esta disenado para ejecutarse en el navegador mediante transformers.js, por lo que su interes principal es el despliegue ligero y sin servidor de transcripcion medica en vietnamita.

Frente a su punto de partida cuantizado a 4 bits, reduce la tasa de palabras erroneas en el conjunto de prueba de 10,75 % a 8,40 % y mejora la precision de terminos medicos del 57,4 % al 70,5 %. La model card documenta de forma inusualmente transparente las pruebas de seguridad, las limitaciones y un cambio de criterio de evaluacion realizado tras observar el resultado de `Babesia`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automatico del habla transformer, cuantizado sobre Cohere Transcribe 2.0 Nano (arquitectura exacta no disponible) |
| Parametros totales | 450 millones (modelo base, no indicado si tras ajuste fino cambia) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits: `q4f16` (371 MB, WebGPU) y `q4` (543 MB, CPU) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo parte de CohereLabs/cohere-transcribe-2.0-nano, un modelo de ASR de 450 millones de parametros. Sobre el se realiza un ajuste fino supervisado utilizando etiquetas corregidas del conjunto de datos ViMedCSS (licencia CC BY 4.0): las transcripciones que nombraban una sustancia distinta de la pronunciada se corrigieron o se descartaron, y se eliminaron palabras que no estaban en la grabacion.

Los pesos publicados se situan "a medio camino" entre el modelo de partida y el modelo completamente entrenado, sin que la model card detalle el numero de pasos, la composicion final del conjunto de entrenamiento ni el regimen de hiperparametros. La cuantizacion a 4 bits mantiene el mismo layout que onnx-community/cohere-transcribe-2.0-nano-ONNX. No se reporta el uso de RLHF ni DPO, ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

La model card documenta ademas un evento de gobernanza relevante: la primera comprobacion de seguridad comparaba el archivo 4 bits con el modelo de partida sin comprimir y daba un resultado deficiente en la palabra "Babesia" (1 de 7 aciertos frente a 4 de 7). Tras observar ese resultado se cambio el criterio para comparar modelos comprimidos de la misma forma, y se anadio una comprobacion sobre clips reservados como condicion de publicacion.

## Capacidades

- Transcripcion de voz a texto en vietnamita, con soporte de cambio de codigo (vietnamita e ingles en la misma frase).
- Reconocimiento de terminologia medica en ingles embebida en habla vietnamita: farmacos, bacterias y enzimas.
- Salida de marcas temporales por palabra y deteccion de palabras dudosas, segun el codigo de la demo incluido en el repositorio.
- Eliminacion de repeticiones infinitas en la decodificacion (mencionado en la documentacion del codigo).
- Entrada de audio mono a 16 kHz en un `Float32Array`.
- No se documentan capacidades de vision, audio generativo, tool calling, agentes, razonamiento multi-paso ni traduccion.

## Casos de uso

- Transcripcion de clases y seminarios de medicina en vietnamita: el modelo esta disenado para audio de estilo conferencia y puede procesarse en el navegador mediante transformers.js, sin enviar grabaciones a un servidor.
- Aplicacion web de accesibilidad sanitaria: la variante `q4f16` para WebGPU (371 MB) permite transcribir consultas en tiempo casi real en el cliente, adecuada para entornos con requisitos de privacidad.
- Diccionario medico asistido para estudiantes: el reconocimiento de cambio de codigo permite capturar nombres de farmacos y enzimas en ingles dentro de explicaciones en vietnamita, con marcas temporales para revisar el audio.
- Generacion de borradores de notas de voz: las marcas temporales y las senales de incertidumbre permiten que un revisor humano verifique los terminos criticos antes de dar por valida la transcripcion.
- Aplicaciones offline para zonas con conectividad limitada: la variante `q4` (543 MB) funciona en CPU y puede empaquetarse con la aplicacion sin dependencia de red.
- Evaluacion comparativa de compresion en ASR: el repositorio incluye codigo y resultados detallados que sirven de referencia metodologica para otros proyectos que cuantizan modelos de transcripcion a 4 bits.

## Benchmarks y rendimiento

Datos proporcionados en la model card (conjunto de prueba reservado, puntuado una sola vez; solo cuentan las palabras presentes en la grabacion):

| Modelo | Palabras erroneas, prueba | Terminos correctos, prueba | Palabras erroneas, dificil | Terminos correctos, dificil |
|---|---|---|---|---|
| Este modelo, 4 bits | 8,40 % | 70,5 % | 12,17 % | 48,5 % |
| Punto de partida, 4 bits | 10,75 % | 57,4 % | 14,08 % | 44,9 % |
| Cohere Transcribe 2, 2 mil millones de parametros, sin ajuste, precision completa | 8,04 % | 69,3 % | 11,03 % | 59,7 % |

- Frente a su punto de partida: 2,35 puntos menos de palabras erroneas en prueba (intervalo del 95 %: 1,89 a 2,82) y 13,1 puntos mas de terminos correctos (9,1 a 17,4).
- Frente al modelo de 2 mil millones de parametros: sin diferencia clara en prueba, claramente peor en el conjunto dificil.
- Las puntuaciones corresponden a los archivos `q4` en CPU. Los archivos `q4f16` no se puntuaron; ejecutados en CPU produjeron el mismo texto que `q4` en 298 de 300 clips de validacion.

## Requisitos de hardware

- VRAM de inferencia: no aplica en las variantes documentadas, que se ejecutan en navegador; el repositorio pesa 0,9 GB en total.
- GPU recomendadas: no se listan GPUs concretas; la variante `q4f16` requiere un navegador con WebGPU (la documentacion cita una tarjeta grafica).
- Consumidor: las dos variantes estan pensadas para entorno de navegador y CPU, por lo que caben ampliamente en una GPU de consumo generica; no se especifican modelos.
- Despliegue: transformers.js 4.4.0-next.2 (pipeline `automatic-speech-recognition`, `device: "webgpu"`, `dtype: "q4f16"`), mas los archivos ONNX para CPU con `dtype: "q4"`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (prueba) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VN-Medical-Speech-Recognition-ONNX | 450 M | no disponible | 8,40 % WER, 70,5 % terminos | Apache 2.0 | Hugging Face (ONNX, 4 bits) |
| CohereLabs/cohere-transcribe-2.0-nano (base, 4 bits) | 450 M | no disponible | 10,75 % WER, 57,4 % terminos | no disponible en la informacion | Hugging Face |
| Cohere Transcribe 2 (2 B, sin ajuste, precision completa) | 2 000 M | no disponible | 8,04 % prueba / 11,03 % dificil | no disponible en la informacion | Hugging Face |
| onnx-community/cohere-transcribe-2.0-nano-ONNX | 450 M | no disponible | no evaluado en esta ficha | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- **Fallo previo en la comprobacion de seguridad y cambio posterior de criterio:** la palabra "Babesia" acerto en 1 de 7 casos en el archivo 4 bits frente a 4 de 7 en el modelo sin comprimir; la comprobacion se modifico despues de observar ese resultado para comparar modelos comprimidos de la misma forma.
- **Nombres raros incorrectos:** en el conjunto dificil, aproximadamente la mitad de los terminos tienen al menos una letra erronea. Se recomienda contrastar cada nombre de farmaco o enfermedad y cada dosis con el audio.
- **No apto para diagnostico, prescripcion o historiales** sin revision humana del texto.
- **Audio de aula, no de clinica:** no se midieron salas ruidosas, audio telefonico ni varias personas hablando a la vez.
- **Solo vietnamita:** en 19 clips integramente en ingles, la tasa de palabras erroneas es del 17,4 %, similar a la del modelo de partida.
- **Sesgos:** no se documentan sesgos conocidos.
- **Uso comercial:** la licencia Apache 2.0 no documenta restricciones adicionales, aunque la model card advierte explicitamente contra el uso sin supervision en diagnostico, prescripciones o historiales.
- **Variante `q4f16` sin evaluar:** su comportamiento de calidad solo se infiere por equivalencia de texto con `q4` en 298 de 300 clips de validacion en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhathao-tran/VN-Medical-Speech-Recognition-ONNX
- Demo: https://tranlynhathao.github.io/VN-Medical-Speech-Recognition/
- Codigo y metodo: https://github.com/tranlynhathao/VN-Medical-Speech-Recognition
- Documentacion de la regla de puntuacion final: https://github.com/tranlynhathao/VN-Medical-Speech-Recognition/blob/main/docs/final-scoring.md
- Codigo de la demo web: https://github.com/tranlynhathao/VN-Medical-Speech-Recognition/tree/main/web/lib
- Conjunto de datos ViMedCSS: https://huggingface.co/datasets/tensorxt/ViMedCSS
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Referencia de formato ONNX: https://huggingface.co/onnx-community/cohere-transcribe-2.0-nano-ONNX
