# youyouyouyou/syki-ghost

## Resumen

syki-ghost es un modelo de autocompletado inline (ghost text) especializado en japones, disenado para funcionar en la CPU de un portatil sin GPU dedicada y de forma completamente offline. Lo desarrolla el autor youyouyouyou (cuantizacion por youshinh) como componente del proyecto syki, un editor con sugerencias de texto fantasma que se aceptan pulsando la tecla Tab. Su proposito no es la generacion libre de texto, sino predecir la siguiente frase breve o linea de lista en informes tecnicos y de negocio en japones, con una latencia objetivo de decenas de milisegundos.

El modelo deriva del modelo base sbintuitions/sarashina2.2-0.5b (licencia MIT), sobre el que se aplica poda estructural de capas (de 24 a 16 capas en la version v4.7), recorte del vocabulario japones a 24.576 tokens, destilacion con datos abiertos y sinteticos, Unlikelihood Loss y DPO para alinear el fin de secuencia temprano. El resultado se distribuye unicamente en formato GGUF cuantizado IQ3_XXS con calibracion imatrix, ocupando 177,98 MiB.

La relevancia actual esta en que demuestra que un modelo de 0,5B de parametros, podado y cuantizado agresivamente, puede ofrecer autocompletado util y de baja latencia (P50 de 61,9 ms con 6 hilos en CPU) sin enviar datos a la nube. Esto lo hace atractivo para entornos con requisitos de privacidad estrictos o equipos sin acelerador grafico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de sarashina2.2-0.5b, podado de 24 a 16 capas) |
| Parametros totales | 416.851.200 (modelo base); el GGUF distribuido corresponde al modelo podado de 16 capas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (valor usado en la configuracion de referencia con `-c 2048`) |
| Tipos de cuantizacion | IQ3_XXS con imatrix (unica cuantizacion publicada) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only heredado de sbintuitions/sarashina2.2-0.5b. Sobre esa base se aplica poda estructural de capas, reduciendo de 24 a 16 capas en la version v4.7 (la v4.1 usaba 12 capas). Tambien se recorta el vocabulario japones a 24.576 tokens para reducir el tamano del embedding y acelerar la inferencia en CPU.

El entrenamiento combina destilacion a partir de datos 100% abiertos y sinteticos, una funcion de perdida Unlikelihood Loss y una fase de DPO orientada a alinear el fin de secuencia temprano (early EOS), de modo que el modelo deje de generar en cuanto completa una frase corta. La cuantizacion IQ3_XXS se calibra con imatrix. El objetivo de diseno es producir completaciones de aproximadamente 11 caracteres (5,6 tokens de media) en lugar de parrafos largos, lo que reduce el coste computacional y evita sugerencias intrusivas.

## Capacidades

- Autocompletado inline de texto japones (ghost text) con sugerencias breves y no intrusivas.
- Generacion de lineas de lista y plantillas estructuradas tras un encabezado (por ejemplo, secciones de informes).
- Completado especializado en informes de negocio e ingenieria: informes de incidencias, actualizaciones de progreso, actas de reunion, especificaciones y registros de calidad y fabricacion.
- Inferencia en CPU sin GPU dedicada, con latencia baja (P50 de 61,9 ms con 6 hilos).
- Funcionamiento 100% local y offline, sin llamadas a servicios externos.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado en editores de texto y herramientas ofimaticas: el modelo predice la siguiente frase breve mientras el usuario escribe y la muestra como texto fantasma aceptable con Tab, gracias a su latencia de decenas de milisegundos en CPU.
- Redaccion de informes de incidencias: partiendo de un encabezado como el de un informe de fallos, genera lineas de plantilla (fecha de ocurrencia, alcance del impacto) que el usuario completa, lo que acelera la estructura inicial del documento.
- Actas de reunion y actualizaciones de progreso: sugiere lineas de lista concisas adaptadas al registro formal japones de negocio, reduciendo el esfuerzo de formateo.
- Registros de calidad y fabricacion: completa campos y plantillas repetitivas en registros tecnicos, donde la consistencia de formato es importante.
- Despliegue en entornos con privacidad estricta: al ejecutarse offline en CPU, permite autocompletado sin enviar texto del usuario a la nube, adecuado para sectores regulados.
- Integracion en herramientas de escritorio ligeras: su tamano de 178 MiB y su compatibilidad con llama.cpp permiten empaquetarlo dentro de aplicaciones sin dependencias de GPU.
- Asistencia en portatiles sin GPU: ofrece sugerencias utiles en equipos de gama baja donde no es viable ejecutar modelos mayores.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a una evaluacion propia con 200 prompts japoneses diversos, ejecutada con llama.cpp b12818 (`-ngl 0 -t 6 -c 2048`, `temperature=0.0`, `repeat_penalty=1.05`, `max_tokens=24`), con puntuacion de 0 a 2 asignada por Qwen3-4B-Instruct-2507.

| Metrica | Resultado (v4.7, 16L+DPO) |
|---|---|
| Velocidad de inferencia en CPU (6 hilos) | P50 61,9 ms |
| Tamano de fichero | 177,98 MiB (186.622.784 B) |
| Longitud media de salida | 11,4 caracteres (5,6 tokens) |
| Suite de informes de negocio e ingenieria (300 prompts) | Media 1,607 / 2,000 (64,7% listas para aceptar, 4,0% rotas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula en modo CPU; en GPU, el modelo IQ3_XXS de 178 MiB cabe holgadamente en cualquier GPU con mas de 1 GB de memoria.
- GPU recomendadas: no requiere GPU dedicada; funciona con Vulkan o CUDA mediante `-ngl 99` en llama.cpp si se dispone de una.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en CPU de portatiles sin acelerador.
- Opciones de despliegue: llama.cpp (`llama-server`), integracion directa en la aplicacion syki y cualquier runtime compatible con GGUF.
- Latencia y throughput: P50 de 61,9 ms por completacion con 6 hilos de CPU y contexto de 2048 tokens; no se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syki-ghost (este) | 0,5B base, podado a 16 capas | 2048 | Autocompletado japones en CPU | MIT | GGUF en Hugging Face |
| sbintuitions/sarashina2.2-0.5b | 0,5B | no disponible | Modelo base japones de proposito general | MIT | Hugging Face |
| Modelos de autocompletado genericos | no disponible | no disponible | Autocompletado multilingue | variable | variable |

No se dispone de datos de rendimiento comparativos con alternativas especificas de autocompletado en japones en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para japones; no se garantiza un comportamiento correcto en otros idiomas.
- Su proposito es el autocompletado breve: no es adecuado para generacion de texto larga, razonamiento complejo ni tareas de codigo.
- Al ser un modelo de 0,5B podado y cuantizado a IQ3_XXS, la fidelidad respecto al modelo base es limitada y puede producir completaciones incoherentes en dominios fuera de los informes de negocio e ingenieria.
- Riesgo de alucinacion en contenido factual; las sugerencias deben revisarse antes de aceptarse.
- La cuantizacion IQ3_XXS es agresiva y puede degradar la calidad frente a precisiones mayores, aunque no se publican comparativas de calidad por cuantizacion.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base sarashina2.2-0.5b y de los datos de destilacion.
- No se documentan sesgos especificos; al entrenarse con datos sinteticos y abiertos, puede reflejar sesgos de esas fuentes.
- La ventana de contexto de 2048 tokens limita el contexto disponible para desambiguar sugerencias en documentos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youyouyouyou/syki-ghost
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-0.5b
- Repositorio del proyecto syki: https://github.com/youshinh/syki
- Descarga directa del GGUF v4.7: https://huggingface.co/youshinh/syki-ghost/resolve/main/syki-ghost-v4.7-IQ3_XXS.gguf
- Video de presentacion (EN): https://youtu.be/EKQ3n2gvK8s
- Video de presentacion (JA): https://youtu.be/Oflt-sd5Lps
