# youyouyouyou/syki-ghost

## Resumen

syki-ghost es un modelo de autocompletado inline en japones (ghost text) disenado para funcionar en CPU de PC sin GPU discreta. Lo publica el usuario youyouyouyou (con la cuantizacion atribuida a youshinh) como un fine-tune del modelo base sbintuitions/sarashina2.2-0.5b, de licencia MIT, y forma parte del proyecto de escritorio syki. Su funcion concreta es predecir la siguiente frase corta o linea de informe estructurada mientras el usuario escribe, aceptandose con la tecla Tab y de forma totalmente offline.

El modelo esta optimizado para contenidos de negocio e ingenieria en japones: informes de incidencias, actualizaciones de progreso, actas de reunion, especificaciones y registros de calidad y fabricacion, ademas de completar listas de vinietas tras un encabezado. La version v4.7 ocupa 177,98 MiB en cuantizacion IQ3_XXS y reporta una latencia P50 de 61,9 ms con 6 hilos de CPU, con una salida media de 11,4 caracteres (5,6 tokens), lo que evita generaciones largas que rompan el flujo de escritura. Su relevancia actual radica en ofrecer una alternativa local y de bajo coste a los autocompletados en la nube, con licencia permisiva y datos de entrenamiento completamente abiertos o sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de sbintuitions/sarashina2.2-0.5b, podado a 16 capas (v4.7) |
| Parametros totales | No disponible (el autor no verifica el recuento de parametros; el base es de 0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (valor usado en las pruebas con llama.cpp) |
| Tipos de cuantizacion | IQ3_XXS con imatrix |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/sarashina2.2-0.5b, un transformer de 0,5 mil millones de parametros, y se somete a una poda estructurada de capas (de 24 a 16 capas en la version v4.7) junto con un recorte del vocabulario japones a 24.576 tokens. El entrenamiento incluye destilacion con datos 100% abiertos y sinteticos, Unlikelihood Loss y DPO orientado a alinear un EOS temprano, de modo que el modelo termine la sugerencia tras una frase corta en lugar de continuar parrafos. La cuantizacion final IQ3_XXS se calibra con imatrix.

Las versiones publicadas mantienen la misma estrategia de compresion con distintos numeros de capas: v4.7 (16 capas + DPO, recomendada, 177,98 MiB), v4.1 (12 capas, 142,00 MiB) y v3.1 (16 capas, legado, 178,21 MiB). No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto corto orientada a autocompletado inline (ghost text) en japones.
- Sugerencias de frases concisas de aproximadamente 11 caracteres de media.
- Plantillas de lineas de informe estructuradas (incidencias, progreso, actas, especificaciones, calidad).
- Completado de listas de vinietas tras encabezados Markdown.
- Inferencia local con llama.cpp, tanto en CPU como en GPU (Vulkan/CUDA).
- Compatibilidad con el endpoint /v1/completions de llama-server y con la aplicacion syki.
- No se documenta soporte de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Autocompletado de informes de incidencias: al escribir el encabezado "障害報告書", el modelo genera plantillas de campos como fecha y alcance en una sola pasada, gracias a la detencion en salto de doble linea y a su EOS temprano.
- Redaccion de actas de reunion en japones: sugiere frases cortas de resumen o acuerdos mientras se toman notas, manteniendose por debajo de 24 tokens para no interrumpir el flujo.
- Registros de calidad y fabricacion: completa lineas repetitivas de registro con terminologia tecnica japonesa, con latencia inferior a 100 ms en CPU de portatil.
- Editores de texto o IDE para desarrolladores japoneses: integracion como motor de ghost text via llama-server en local, sin enviar datos a servicios externos.
- Entornos sin GPU y con requisitos de privacidad: al caber en 178 MiB y ejecutarse con -ngl 0, se puede desplegar en portatiles corporativos sin conexion.
- Prototipado de asistentes de escritura offline: uso como base ligera en aplicaciones de escritorio que requieran sugerencias inmediatas y licencia MIT.
- Automatizacion de plantillas documentales: generacion de viñetas tras encabezados en documentos tecnicos en japones mediante llamadas directas a /v1/completions.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Velocidad de inferencia en CPU (6 hilos) | P50 61,9 ms | llama.cpp b12818, -ngl 0 -t 6 -c 2048 |
| Tamano del archivo | 177,98 MiB (186.622.784 bytes) | IQ3_XXS, v4.7 |
| Longitud media de salida | 11,4 caracteres (5,6 tokens) | temperature 0,0, repeat_penalty 1,05 |
| Suite de informes de negocio e ingenieria (300 prompts) | Media 1,607 / 2,000; 64,7% listas para aceptar; 4,0% rotas | Evaluacion con Qwen3-4B-Instruct-2507 como juez |
| Resumen de benchmark con 200 prompts japoneses diversos | Datos parciales en la informacion disponible | CPU 6 hilos, escala 0-2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo IQ3_XXS pesa 177,98 MiB; la huella en memoria es ligeramente superior al cargar el modelo y la cache de contexto de 2048 tokens.
- GPU recomendadas: no requiere GPU; funciona en CPU con 6 hilos. En GPU, el autor indica soporte via Vulkan o CUDA con -ngl 99, sin modelos concretos especificados.
- Cabe en cualquier GPU de consumo e incluso en portatiles sin GPU discreta.
- Opciones de despliegue: llama.cpp (llama-server), aplicacion syki (descarga integrada) y cualquier runtime compatible con GGUF.
- Latencia y throughput: P50 de 61,9 ms con 6 hilos de CPU en la configuracion de prueba; el throughput no esta especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syki-ghost v4.7 | Base 0,5B, podado a 16 capas | 2048 | Autocompletado japones en CPU | MIT | GGUF en Hugging Face |
| sbintuitions/sarashina2.2-0.5b | 0,5B | No disponible | LLM japones generalista | MIT | Hugging Face |
| syki-ghost v4.1 | Base 0,5B, podado a 12 capas | 2048 | Autocompletado japones en CPU | MIT | GGUF (142,00 MiB) |
| syki-ghost v3.1 | Base 0,5B, 16 capas | No disponible | Autocompletado japones (legado) | MIT | GGUF (178,21 MiB) |

No se dispone de datos comparativos frente a otros motores de autocompletado japones en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en japones; no soporta otros idiomas de forma fiable.
- Disenado para salidas muy cortas (media de 11,4 caracteres); no es adecuado para generacion de texto largo, razonamiento ni codigo.
- El 4,0% de salidas en la suite de 300 prompts se clasifico como rotas o fuera de tema, y un porcentaje adicional requiere edicion menor.
- Contexto limitado a 2048 tokens en las pruebas; no se documenta una ventana mayor.
- Requiere parametros de inferencia especificos (temperature 0,0, repeat_penalty 1,05, max_tokens 24, stop en doble salto de linea) para evitar bucles y truncamientos.
- No hay verificacion del recuento de parametros por parte del autor.
- Licencia MIT permisiva, sin restricciones de uso comercial conocidas, pero conviene revisar el archivo LICENSE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/youyouyouyou/syki-ghost
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-0.5b
- Repositorio syki: https://github.com/youshinh/syki
- Descarga directa v4.7: https://huggingface.co/youshinh/syki-ghost/resolve/main/syki-ghost-v4.7-IQ3_XXS.gguf
- Video de presentacion (EN): https://youtu.be/EKQ3n2gvK8s
- Video de presentacion (JA): https://youtu.be/Oflt-sd5Lps
