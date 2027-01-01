# zerodram/SmolLM2-ZeroDRAM

## Resumen

SmolLM2-ZeroDRAM es un paquete de dos modelos conversacionales compactos (135 y 360 millones de parametros) derivados de SmolLM2-135M-Instruct y SmolLM2-360M-Instruct de Hugging Face, recompresionados por el proyecto ZeroDRAM (autor `zerodram`) en un formato propietario `.zdram`. El objetivo del proyecto es demostrar que un modelo conversacional puede ejecutarse con un pico de memoria de entre 6,6 y 10 MB en el dispositivo, manteniendo capacidades de chat en ingles sencillo.

Los archivos no contienen los pesos originales: el compresor de ZeroDRAM redondea y reajusta los pesos de los SmolLM2 base, por lo que las respuestas difieren de las del modelo original. Existen dos variantes por tamano (una orientada a velocidad y otra al minimo consumo de memoria) con los mismos pesos en distinta forma. Solo funcionan con el runtime ZeroDRAM 1.0 o superior, no con llama.cpp, Transformers ni otros motores.

La relevancia actual del proyecto es de caracter experimental e investigador: sirve para evaluar inferencia en entornos con restricciones severas de memoria (microcontroladores, sistemas embebidos, dispositivos muy limitados) y para probar el runtime de ZeroDRAM en un minuto. No es apto para tareas de produccion que requieran fiabilidad factual. La licencia es Apache-2.0, igual que los modelos originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2; no se detallan capas ni dimensiones en la información disponible) |
| Parámetros totales | 135 M (variante 135m) y 360 M (variante 360m) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en nombre estandar (compresión propietaria ZeroDRAM en formato `.zdram`; variantes "fast" y de mínima memoria) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zdram` propietario (no compatible con safetensors, GGUF ni Transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de los modelos SmolLM2-Instruct de Hugging Face (transformer decoder-only) en sus variantes de 135 M y 360 M de parámetros, afinadas para instrucciones y conversación. El autor no publica detalles adicionales sobre el dataset de preentrenamiento, número de tokens, composición ni si se empleó RLHF o DPO en las variantes originales; esa información debe consultarse en las model cards de SmolLM2-135M-Instruct y SmolLM2-360M-Instruct.

La innovación específica del proyecto es de compresión, no de arquitectura: el compresor de ZeroDRAM toma los pesos originales, los redondea y los reajusta para obtener representaciones muy compactas (67–235 MB por archivo) que el runtime ZeroDRAM descarga por bloques según el límite de memoria configurado (`--memory`, en MB). El parámetro `--memory` afecta únicamente a la velocidad, no a la salida: los archivos "fast" y los de mínima memoria contienen los mismos pesos en distinta forma y producen las mismas respuestas. El autor documenta la comparación de fidelidad frente a archivos para llama.cpp en `docs/results.md` del repositorio.

## Capacidades

- Generación de texto conversacional en ingles sencillo (el modelo original es de tipo chat, afinado para instrucciones).
- Respuestas en inglés básico; el autor advierte explícitamente de que el modelo "a menudo se equivoca".
- Inferencia bajo límites estrictos de memoria (hasta 6,6–10 MB en la variante de mínima memoria).
- Modo servidor con interfaz compatible con la API de OpenAI mediante el subcomando `serve` de ZeroDRAM.
- Capacidades multilingües: limitadas al inglés.
- Razonamiento avanzado, código, llamadas a herramientas (tool calling), visión y audio: no están documentadas ni declaradas en la model card.

## Casos de uso

- Evaluación del runtime ZeroDRAM: primera prueba en menos de un minuto mediante `zerodram get smollm2-360m` y `zerodram chat`, útil para validar la instalación y el comportamiento del motor de compresión.
- Inferencia en dispositivos embebidos con memoria muy limitada: con un pico de 6,6–10 MB (más el archivo en la caché del sistema en las variantes "fast"), puede integrarse en sistemas sin GPU ni gran RAM para generar respuestas cortas en inglés.
- Experimentación en investigación sobre compresión de modelos: compara la calidad de las salidas de estos archivos frente a los originales y frente a cuantizaciones para llama.cpp, usando los resultados publicados en `docs/results.md`.
- Pruebas de integración con API compatible con OpenAI: `zerodram serve smollm2-360m` permite conectar clientes existentes que hablen con endpoints estilo OpenAI para validar protocolos y flujos, no para calidad de respuesta.
- Demostraciones educativas: el modelo cabe y funciona en hardware mínimo, lo que permite explicar en una práctica el flujo completo de un chat LLM con restricciones de memoria muy agresivas.
- Validación de pipelines de despliegue en entornos aislados: los archivos incluyen hashes SHA-256 publicados, lo que facilita verificar integridad en despliegues offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica medidas de rendimiento de inferencia en un MacBook Air M4 calculadas sobre respuestas completas a ocho preguntas:

| Archivo | Tamaño | Uso previsto | Memoria | Tokens/s (M4) |
|---|---|---|---|---|
| `compact-360m-fast.zdram` | 235 MB | velocidad | 10 MB + archivo en caché del sistema | 351 |
| `compact-360m.zdram` | 191 MB | mínima memoria | 7,9 MB totales | 22 |
| `compact-135m-fast.zdram` | 83 MB | velocidad | 7 MB + archivo en caché del sistema | 770 |
| `compact-135m.zdram` | 67 MB | mínima memoria | 6,6 MB totales | 54 |

Los hashes SHA-256 de los cuatro archivos están publicados en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el mismo sentido que un modelo GPU; el requisito declarado es de memoria del sistema. Variantes de mínima memoria: 6,6 MB (135m) y 7,9 MB (360m) para todo el programa. Variantes "fast": 7 MB y 10 MB de memoria, más el archivo completo (83–235 MB) en la caché del sistema.
- GPU recomendadas: no disponible; no se documenta uso de GPU.
- Cabe en GPU de consumo: sí, en la práctica cualquier sistema con al menos esas cantidades de memoria, aunque el trabajo recae en CPU; no se especifican requisitos mínimos de CPU.
- Opciones de despliegue: exclusivamente el runtime ZeroDRAM 1.0 o superior (aplicación para macOS, Windows 10/11, Linux x86-64 y arm64; CLI `chat` y `serve`; compilación desde fuente). No compatible con vLLM, llama.cpp, TGI, Ollama ni Transformers.
- Latencia y throughput estimados: 770 tokens/s (135m-fast), 351 tokens/s (360m-fast), 54 tokens/s (135m) y 22 tokens/s (360m) en MacBook Air M4, medidos sobre respuestas completas a ocho preguntas. `--memory` ajusta la latencia sin cambiar la salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-ZeroDRAM (135m/360m) | 135 M / 360 M | no disponible | 351–770 tk/s (fast) o 22–54 tk/s (mínima memoria) en M4; calidad inferior al original | Apache-2.0 | solo runtime ZeroDRAM |
| SmolLM2-360M-Instruct | 360 M | no disponible en esta ficha | fidelidad de referencia; benchmark no disponible aquí | Apache-2.0 | Transformers, llama.cpp, etc. |
| SmolLM2-135M-Instruct | 135 M | no disponible en esta ficha | fidelidad de referencia; benchmark no disponible aquí | Apache-2.0 | Transformers, llama.cpp, etc. |
| Cuantizaciones GGUF de SmolLM2 para llama.cpp | 135 M / 360 M | no disponible | comparativa publicada en `docs/results.md` de ZeroDRAM | Apache-2.0 | llama.cpp y derivados |

La diferencia clave de SmolLM2-ZeroDRAM frente a los modelos originales y sus cuantizaciones GGUF es el pico de memoria de un dígito en MB, a cambio de mayor divergencia en las respuestas y de depender de un runtime propietario.

## Limitaciones y advertencias

- Los pesos no son los originales: fueron redondeados y reajustados por el compresor de ZeroDRAM, por lo que las respuestas difieren de SmolLM2-Instruct.
- El propio autor advierte de que los modelos hablan ingles sencillo y "a menudo se equivocan"; el riesgo de alucinación es alto y no apto para tareas factuales de producción.
- Idioma limitado al inglés; no hay soporte documentado de otros idiomas.
- Compatibilidad restringida al runtime ZeroDRAM 1.0 o superior; no funciona con llama.cpp, Transformers ni otros programas, lo que ata el despliegue a un proyecto de un único autor.
- El proyecto no está hecho ni verificado por Hugging Face.
- No se documentan sesgos específicos, longitud de contexto máxima ni datos de entrenamiento en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero la matriz de riesgos de la cuantización propietaria (sin evaluación de calidad publicada en benchmarks estándar) desaconseja su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerodram/SmolLM2-ZeroDRAM
- Repositorio ZeroDRAM: https://github.com/zerodram/zerodram
- Resultados comparativos: https://github.com/zerodram/zerodram/blob/main/docs/results.md
- Documentación de compresión: https://github.com/zerodram/zerodram/blob/main/docs/compression.md
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Descargas por plataforma: macOS (https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-mac.zip), Windows (https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-windows.zip), Linux x86-64 (https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-x86_64.tar.gz), Linux arm64 (https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-aarch64.tar.gz)
