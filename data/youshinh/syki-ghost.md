# youshinh/syki-ghost

## Resumen

`syki-ghost` es un modelo de autocompletado inline (ghost text) para japones, desarrollado por `youshinh` como pieza del proyecto de editor `syki`. Deriva mediante fine-tuning de `sbintuitions/sarashina2.2-0.5b` (licencia MIT) y se distribuye unicamente en formato GGUF cuantizado en `IQ3_XXS` con matriz de importancia (`imatrix`), pensado para ejecutarse en CPU sin GPU dedicada.

Su proposito no es la generacion de texto generalista, sino predecir frases cortas en japones (media de 11,4 caracteres y 5,6 tokens) que el usuario acepta con la tecla Tab mientras escribe. La version v4.7 esta ajustada especificamente para informes empresariales y de ingenieria japoneses: informes de incidentes, actualizaciones de progreso, actas de reunion, especificaciones y registros de calidad o fabricacion.

La relevancia practica reside en su perfil de latencia y tamano: 177,98 MiB en disco y una mediana de 61,9 ms por inferencia con 6 hilos de CPU en un portatil sin GPU, con inferencia 100% local y offline. El modelo reduce la profundidad de la red base de 24 a 16 capas y recorta el vocabulario japones a 24.576 tokens para lograr ese rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de `sbintuitions/sarashina2.2-0.5b`, con poda estructurada de capas (24L a 16L en v4.7) y vocabulario japones reducido a 24.576 tokens |
| Parametros totales | No disponible (la model card no publica el recuento de parametros; el tamano del repo es de 0,5 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma explicita; los ejemplos de uso lanzan `llama-server` con `-c 2048` |
| Tipos de cuantizacion | `IQ3_XXS` con `imatrix` (unica cuantizacion publicada) |
| Idiomas soportados | Japones (`ja`) |
| Licencia | MIT |
| Formato de pesos | GGUF (para `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo parte de `sbintuitions/sarashina2.2-0.5b`, un transformer decoder-only japones de la familia Sarashina 2.2 de SB Intuitions, y aplica un proceso de compresion en dos ejes: poda estructurada de capas (de 24 a 16 capas en la version v4.7) y recorte del vocabulario japones hasta 24.576 tokens. Sobre esa base se realiza un fine-tuning orientado a la tarea de autocompletado, con datos 100% abiertos y sinteticos de destilacion, funcion de perdida Unlikelihood Loss y una etapa de DPO para alinear el final temprano de secuencia (early EOS), lo que evita completados excesivamente largos.

La cuantizacion se realiza con `IQ3_XXS` y calibracion mediante matriz de importancia (`imatrix`), lo que permite mantener calidad aceptable en un peso de 177,98 MiB. La model card indica que tanto los datos de entrenamiento y destilacion como los de calibracion de la cuantizacion son abiertos o sinteticos. Se publican tres artefactos GGUF: v4.7 (16 capas + DPO, recomendado), v4.1 (12 capas) y v3.1 (16 capas, heredado por compatibilidad con versiones antiguas de `syki`).

## Capacidades

- Autocompletado inline de tipo ghost text: predice la siguiente frase corta en japones mientras el usuario escribe, aceptable con Tab.
- Generacion de plantillas de lineas estructuradas para informes empresariales y de ingenieria: informes de incidentes, actualizaciones de progreso, actas de reunion, especificaciones y registros de fabricacion o calidad.
- Completado de listas de vinetas cortas inmediatamente despues de un encabezado, con parada limpia antes de iniciar nuevos parrafos mediante `stop` en doble salto de linea.
- Control de longitud: media de 11,4 caracteres (5,6 tokens) por completado, con `max_tokens` recomendado de 24.
- Inferencia 100% local y offline en CPU, sin dependencia de servicios externos.
- Compatibilidad con endpoints tipo OpenAI a traves de `llama-server` (`/v1/completions`), con la etiqueta `endpoints_compatible`.
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio ni capacidades de agente multi-paso.

## Casos de uso

- Autocompletado en editores de texto y notas: el modelo se invoca en cada pausa de tecleo para sugerir la continuacion de una frase en japones; su mediana de 61,9 ms en CPU con 6 hilos permite mostrarla sin interrumpir el flujo de escritura.
- Redaccion de informes de incidentes: con un encabezado como el de un informe de fallo, el modelo completa lineas de plantilla concisas (causa, impacto, accion correctiva) gracias al ajuste especifico sobre el conjunto de 300 prompts de informes empresariales y de ingenieria.
- Actas de reunion y actualizaciones de progreso: al escribir un titulo de seccion, el modelo genera vinetas cortas de estado o acuerdos; la parada en doble salto de linea evita que se extienda a parrafos completos.
- Registros de calidad y fabricacion: en plantillas de turnos o incidencias de planta, el modelo sugiere la linea siguiente con vocabulario tecnico japones, ejecutandose en el propio portatil del operario sin conexion a red.
- Integracion en el editor `syki`: descarga en un clic desde Ajustes, con `repeat_penalty` de 1,05 y guardas ligeras de bucle y truncado aplicadas por la aplicacion.
- Despliegue en entornos con requisitos de privacidad: al ser 100% local y offline con licencia MIT, es apto para documentos internos que no pueden salir de la maquina del usuario.
- Servicio de autocompletado ligero en portatiles sin GPU: mediante `llama-server -ngl 0 -t 6 -c 2048`, con un consumo de disco de 178 MiB y sin necesidad de acelerador.

## Benchmarks y rendimiento

La model card publica metricas propias de la tarea de autocompletado, no benchmarks academicos estandar:

| Metrica | Resultado (v4.7, 16L+DPO) |
|---|---|
| Velocidad de inferencia en CPU (6 hilos) | P50 61,9 ms |
| Tamano de fichero | 177,98 MiB (186.622.784 B) |
| Longitud media de salida | 11,4 caracteres (5,6 tokens) |
| Suite de informes empresariales y de ingenieria (300 prompts) | Media 1,607 / 2,000 (64,7% listos para aceptar, 4,0% rotos) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto pesa 177,98 MiB, por lo que la huella en memoria es del orden de unos pocos cientos de MiB segun el contexto configurado (`-c 2048` en los ejemplos).
- GPU recomendadas: no se especifican modelos concretos; la model card indica que funciona con Vulkan o CUDA mediante `-ngl 99`, pero el caso de uso principal es CPU.
- Cabe en cualquier GPU de consumo e incluso en equipos sin GPU dedicada: el escenario de referencia es un portatil solo-CPU con 6 hilos.
- Opciones de despliegue: `llama.cpp` (`llama-server`), la aplicacion `syki` (descarga integrada) y cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: P50 de 61,9 ms por inferencia en CPU con 6 hilos; el throughput no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `syki-ghost` (v4.7) | No disponible (base 0,5B, podada a 16 capas) | No disponible (ejemplos con 2048) | Autocompletado ghost text en japones, solo CPU | MIT | GGUF en Hugging Face |
| `sbintuitions/sarashina2.2-0.5b` | 0,5B (nominal) | No disponible | LLM japones generalista | MIT | Pesos completos en Hugging Face |
| `syki-ghost` v4.1 | No disponible (12 capas) | No disponible | Autocompletado ghost text, version mas ligera (142 MiB) | MIT | GGUF en Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de autocompletado en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en japones y en la tarea de autocompletado corto; no es adecuado para generacion de texto largo, razonamiento, codigo ni conversacion multi-turno.
- No soporta tool calling, function calling ni modo de razonamiento, por lo que no debe usarse como base para agentes.
- La cuantizacion `IQ3_XXS` es agresiva (3 bits), lo que puede degradar la calidad linguistica frente a los pesos originales de Sarashina 2.2; la propia model card reporta un 4,0% de completados rotos en su suite de evaluacion.
- Riesgo de alucinacion en contenidos tecnicos: al ser un modelo de 0,5B podado, las sugerencias deben revisarse antes de aceptarse en informes de incidentes o registros de calidad.
- El recorte de vocabulario a 24.576 tokens puede limitar el manejo de terminos tecnicos poco frecuentes o prestamos de otros idiomas.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero el modelo hereda las caracteristicas y sesgos de su modelo base.
- El recuento de parametros no esta verificado por el autor, por lo que no deben inferirse requisitos de memoria a partir de el.
- La model card no documenta sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-ghost
- Fichero recomendado (v4.7, IQ3_XXS): https://huggingface.co/youshinh/syki-ghost/resolve/main/syki-ghost-v4.7-IQ3_XXS.gguf
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-0.5b
- Repositorio del proyecto syki: https://github.com/youshinh/syki
- Ultima release de syki: https://github.com/youshinh/syki/releases/latest
- Video de presentacion (EN): https://youtu.be/EKQ3n2gvK8s
- Video de presentacion (JA): https://youtu.be/Oflt-sd5Lps
