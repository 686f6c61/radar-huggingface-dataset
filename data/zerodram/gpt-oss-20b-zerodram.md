# zerodram/gpt-oss-20b-ZeroDRAM

## Resumen
gpt-oss-20b-ZeroDRAM es una reempaquetado y cuantización del modelo openai/gpt-oss-20b de OpenAI, realizada por el autor zerodram para su motor de inferencia ZeroDRAM, que permite ejecutar el modelo en ordenadores sin GPU mediante offload selectivo de expertos a SSD. El modelo base es un transformer MoE de 21.000 millones de parámetros y 32 expertos por capa en 24 capas; el reempaquetado mantiene los 768 expertos exactos en el archivo principal o degrada 87 expertos poco usados a 1,6 bits por peso en la variante rápida.

La propuesta del autor es ejecutar el modelo con un límite de memoria configurable que, en un MacBook Air M4 con 16 GB, va de 54 tokens por segundo con la variante rápida y memoria sin restricción (9,5-9,9 GB) a 7 tokens por segundo con un límite de 4 GB, frente a 34 tokens por segundo y 12,3 GB con llama.cpp usando el GGUF MXFP4. Es relevante ahora porque demuestra que el offload predictivo de expertos a SSD permite modelos de más de 20.000 millones de parámetros en hardware consumer sin tarjeta gráfica, a costa de una desviación de 0,007 en la distribución de probabilidades de las respuestas respecto al original.

La fecha del informe es el 1 de enero de 2027; el autor advierte de que la primera versión del archivo rápido (8.456.175.616 bytes) producía código incorrecto y debe sustituirse por la de 10.544.218.112 bytes, publicada el 29 de diciembre de 2026.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (24 capas, 32 expertos por capa) |
| Parametros totales | 21.000 millones (según el autor: 21 billion weights) |
| Parametros activos | 4 de 32 expertos por capa (cantidad en bytes no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos: 768 exactos en el archivo principal; en el rápido, 681 exactos y 87 a 1,6 bits por peso. Entradas de matrices redondeadas a 8 bits; pesos fuera de los expertos a 6-9 bits |
| Idiomas soportados | en, it, de, fr, es |
| Licencia | apache-2.0 |
| Formato de pesos | `.zdram` (formato propietario de ZeroDRAM) |

## Arquitectura y entrenamiento
El modelo es un transformer de mezcla de expertos (MoE) derivado de openai/gpt-oss-20b. En cada una de las 24 capas hay 32 expertos y cada token activa 4; cada experto ocupa 13 MB. ZeroDRAM carga los expertos en memoria según el límite configurado (`--memory`), predice los expertos siguientes y lee del SSD los que no caben, manteniendo en RAM los de uso más frecuente. El autor indica que el límite de memoria afecta solo a la velocidad y nunca a la respuesta generada.

No se han publicado detalles sobre el entrenamiento del modelo original ni número de tokens, composición del dataset o uso de RLHF/DPO en la información disponible. Respecto a la cuantización, la model card documenta una divergencia de 0,007 en las probabilidades predichas de las respuestas y que el 97,2 % de los tokens más probables coinciden con el original en 16 conversaciones no usadas para seleccionar expertos; la divergencia asciende a 0,055 en los tokens previos a las respuestas (system message y pregunta). En la variante rápida, frente al archivo exacto, la divergencia global sobre 3.850 tokens es 0,013 con un 96,1 % de coincidencia del token más probable.

## Capacidades
- Generación de texto y conversación multi-turno con modo chat.
- Razonamiento explícito opcional mediante etiquetas think, activables con `--think` o desde el botón de la interfaz de chat y desactivadas por defecto.
- Programación: el autor reporta 120 de 120 programas correctos con el archivo exacto (30 Python, 5 JavaScript y 5 SQL, tres veces cada uno) y 118 de 120 con el rápido.
- Matemáticas: 36 de 40 cálculos correctos con el archivo exacto y 38 de 40 con el rápido.
- Multilingüismo en inglés, italiano, alemán, francés y español.
- Interfaz compatible con la API de OpenAI mediante `zerodram serve gpt-oss-20b`.
- No se menciona soporte de tool calling, de agentes multi-paso ni de visión o audio en la información disponible.

## Casos de uso
- Equipos sin GPU: ejecutar un MoE de 21.000 millones de parámetros en un portátil de 16 GB con SSD interno rápido, ajustando `--memory` entre 8 y 9,5 GB para obtener 48-54 tokens por segundo.
- Generación de código en local: el archivo exacto superó las 120 tareas de programación ejecutadas y comprobadas, por lo que se recomienda este archivo para asistencia de código en procesos sin conexión.
- Cálculo y tutoría matemática: acepta razonamiento paso a paso con `--think` y obtuvo 36 de 40 en cálculos aritméticos simples.
- Chat multilingüe en cinco idiomas: la divergencia en italiano es 0,012 y en otros idiomas 0,012, con un 96,7 % y 94,5 % de coincidencia del token más probable respectivamente, adecuado para asistentes en español, italiano, alemán o francés.
- Integración en servidores backend: `serve gpt-oss-20b` expone una interfaz tipo OpenAI con límite de memoria configurable, útil para prototipos en máquinas sin acelerador.
- Despliegue en entornos con SSD rápido: el esquema de predicción y caché de expertos amortiza el coste de lectura; el autor advierte de que el archivo debe residir en un SSD interno rápido.
- Investigación en offload de MoE: la variante rápida documenta una comparación controlada (681 expertos exactos frente a 87 comprimidos a 1,6 bits), útil como referencia para estudiar el impacto de la cuantización selectiva.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card reporta pruebas propias del autor, no exámenes estándar: el autor indica explícitamente que el archivo de 11,5 GB «no ha sido probado con un examen». Los datos disponibles son los siguientes.

| Prueba | gpt-oss-20b.zdram (11,5 GB) | gpt-oss-20b-fast.zdram (10,5 GB) |
|---|---|---|
| Tareas de programación ejecutadas (total) | 120 de 120 | 118 de 120 |
| Python | 90 de 90 | 88 de 90 |
| JavaScript | 15 de 15 | 15 de 15 |
| SQL | 15 de 15 | 15 de 15 |
| Cálculos | 36 de 40 | 38 de 40 |
| Divergencia respecto al original (respuestas) | 0,007 | no disponible |
| Divergencia de la variante rápida frente al exacto (3.850 tokens) | no aplica | 0,013 (96,1 % de coincidencia) |

Desempeño en tokens por segundo medido en MacBook Air M4, 16 GB, ZeroDRAM 4.0:

| Límite de memoria | Archivo rápido | Archivo exacto | Primer token |
|---|---|---|---|
| Sin límite (9,5-9,9 GB) | 54 | 48 | 0,3 s |
| 8 GB | 45 | 35 | 0,6-0,8 s |
| 6 GB | 20 | 14 | 1,2-1,5 s |
| 4 GB | 7 | 6 | 1,8 s |

Frente a llama.cpp en el mismo equipo con el GGUF MXFP4: 34 tokens por segundo y 12,1 GB frente a 9,5 GB de ZeroDRAM.

## Requisitos de hardware
- Memoria: 9,5-9,9 GB sin límite en la variante rápida; el archivo exacto ocupa hasta 11,5 GB de disco, la variante rápida 10,5 GB. El límite se configura en MB con `--memory`.
- GPU: no se requiere tarjeta gráfica; el sistema está pensado para CPU con SSD interno rápido.
- GPU consumer: no se documenta comportamiento en RTX 4090 u otras GPUs; el motor ZeroDRAM funciona por CPU y memoria.
- Plataformas: macOS (app descargable), Windows 10 y 11 (`ZeroDRAM.exe`), Linux x86-64 y arm64.
- Software: ZeroDRAM 4.0 o superior; la variante rápida exige ZeroDRAM 3.8.1 o superior.
- Se puede ejecutar con llama.cpp usando el GGUF MXFP4 (`gpt-oss-20b-MXFP4.gguf`), que ZeroDRAM también abre directamente; el autor indica 34 tokens por segundo y 12,3 GB en ese caso.
- Latencia: primer token entre 0,3 s (sin límite) y 1,8 s (límite de 4 GB).
- Rendimiento: de 54 a 7 tokens por segundo según el límite de memoria en la variante rápida. Con poca memoria el autor indica que Qwen3 30B-A3B-Instruct-2507-ZeroDRAM y Qwen4-35B-A3B-ZeroDRAM son más rápidos.
- vLLM, TGI y Ollama no se mencionan en la documentación disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-ZeroDRAM | 21.000 M totales, 4 de 32 expertos activos | no disponible | 48-54 tok/s a 9,5-9,9 GB; 120 de 120 en tareas de código | apache-2.0 | Hugging Face |
| gpt-oss-20b (original) | 21.000 M (variante MoE) | no disponible | Base de la comparación; divergencia de 0,007 en respuestas | apache-2.0 | openai/gpt-oss-20b |
| gpt-oss-20b-MXFP4.gguf | no disponible | no disponible | 34 tok/s y 12,1 GB en M4 con llama.cpp | no disponible | GGUF referenciado |
| Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | 30.000 M (A3B) | no disponible | Más rápido que este modelo con poca memoria | no disponible | zerodram |
| Qwen4-35B-A3B-ZeroDRAM | 35.000 M (A3B) | no disponible | Más rápido que este modelo con poca memoria | no disponible | zerodram |

## Limitaciones y advertencias
- No es el archivo original de OpenAI: es una cuantización no oficial con pérdida; la divergencia de probabilidades es menor en las respuestas (0,007) que en los tokens de entrada (0,055).
- El autor advierte de que la primera versión del archivo rápido (8.456.175.616 bytes) generaba código incorrecto (4 de 16 tareas); la versión válida tiene 10.544.218.112 bytes.
- El archivo rápido degrada 87 expertos a 1,6 bits; el autor recomienda el archivo exacto si la respuesta debe ser lo mejor posible.
- No hay evaluación en exámenes estandarizados; las pruebas de rendimiento son pequeñas y realizadas por el propio autor.
- La velocidad depende críticamente de la memoria disponible y de que el archivo esté en un SSD interno rápido; con 4 GB cae a 6-7 tokens por segundo.
- El formato `.zdram` solo lo lee ZeroDRAM; no es compatible con safetensors, GGUF ni otros formatos, salvo apertura directa del GGUF MXFP4.
- La longitud de contexto máxima no está documentada.
- Riesgo de sesgo y alucinación: no se documenta información sobre sesgos del modelo cuantizado en la información disponible.
- Licencia apache-2.0, que permite uso comercial, sujeta a las condiciones de la licencia del modelo base; no se detallan restricciones adicionales en la model card.
- El repositorio tiene 0 descargas y 0 me gusta, por lo que no hay validación externa de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zerodram/gpt-oss-20b-ZeroDRAM
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio ZeroDRAM: https://github.com/zerodram/zerodram
- Documentación sobre el archivo ligero: https://github.com/zerodram/zerodram/blob/main/docs/large.md#a-lighter-file-and-why-its-first-version-could-not-program
- Documentación sobre resultados: https://github.com/zerodram/zerodram/blob/main/docs/results.md
- Documentación sobre GGUF: https://github.com/zerodram/zerodram/blob/main/docs/gguf.md
- Documentación sobre la comparación con otros programas: https://github.com/zerodram/zerodram/blob/main/docs/results.md#compared-with-other-programs
- Qwen3-30B-A3B-Instruct-2507-ZeroDRAM: https://huggingface.co/zerodram/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
- Qwen4-35B-A3B-ZeroDRAM: https://huggingface.co/zerodram/Qwen4-35B-A3B-ZeroDRAM
- Descargas de ZeroDRAM: https://github.com/zerodram/zerodram/releases/latest
