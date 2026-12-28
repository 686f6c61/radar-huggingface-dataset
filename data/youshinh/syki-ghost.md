# youshinh/syki-ghost

## Resumen

syki-ghost es un modelo de autocompletado en linea (ghost text) para japones, disenado para ejecutarse en CPU sin GPU dedicada. Lo desarrolla el autor youshinh como parte del proyecto syki y se distribuye en formato GGUF cuantizado. Derivado de sbintuitions/sarashina2.2-0.5b (licencia MIT), el modelo se ha optimizado especificamente para predecir frases cortas o lineas de plantilla en informes empresariales y de ingenieria en japones, aceptandose la sugerencia con la tecla Tab.

La version recomendada, v4.7, emplea una poda estructurada de capas (de 24 a 16 capas), un recorte de vocabulario japones a 24 576 tokens y cuantizacion IQ3_XXS con imatrix. El resultado es un archivo de 177,98 MiB con una latencia P50 de 61,9 ms en CPU de 6 hilos y una longitud media de salida de 11,4 caracteres (5,6 tokens), pensada para no interrumpir el flujo de escritura. Incluye despliegue mediante llama.cpp o llama-server y no requiere conexion a red.

Es relevante ahora porque cubre un nicho concreto (autocompletado japones offline en portatiles sin GPU) con un modelo extremadamente ligero, entrenado con datos abiertos y sinteticos, y con licencia MIT que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de sarashina2.2-0.5b con poda estructurada de capas (16L en v4.7) |
| Parametros totales | No disponible (modelo base de 0.5B; el recuento tras poda no esta detallado) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 2048 tokens (configuracion recomendada en llama-server) |
| Tipos de cuantizacion | IQ3_XXS con imatrix |
| Idiomas soportados | Japones |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se obtiene por destilacion del modelo base sbintuitions/sarashina2.2-0.5b aplicando poda estructurada de capas (de 24 a 16 capas en la version v4.7) y recortando el vocabulario japones a 24 576 tokens. Sobre esa base se realiza un ajuste fino con destilacion de datos 100 % abiertos y sinteticos, funcion de perdida Unlikelihood Loss y DPO con alineacion temprana de EOS. Esta alineacion de fin de secuencia busca generar completados breves en lugar de parrafos largos, que es el comportamiento deseado en ghost text.

La cuantizacion IQ3_XXS se ha calibrado con imatrix, lo que permite reducir el peso de los parametros menos importantes y mantener una calidad aceptable en un archivo de 177,98 MiB. No se reportan en la informacion disponible datos sobre el numero total de tokens de entrenamiento ni sobre composicion detallada del dataset.

## Capacidades

- Generacion de texto con fines de autocompletado en linea (ghost text) en japones, orientada a completados cortos de unos 11 caracteres de media.
- Prediccion de la siguiente frase o linea en informes empresariales y de ingenieria: informes de incidentes, actualizaciones de progreso, actas de reuniones, especificaciones y registros de calidad o fabricacion.
- Completado de listas de vinetas inmediatamente despues de un encabezado, usando plantillas de lineas.
- Compatible con el endpoint `/v1/completions` de llama-server.
- Inferencia completamente local y sin conexion a red.
- Funciona tanto en CPU como en GPU (Vulkan o CUDA) mediante llama.cpp.
- No ofrece tool calling, capacidad de agentes, vision ni audio.
- No tiene modo de razonamiento ni soporte multilingue fuera del japones.

## Casos de uso

- Autocompletado de informes de incidentes en japones: el modelo predice lineas de plantilla como fecha de incidencia o ambito de impacto a partir de un encabezado, aceptandose con Tab y manteniendo un flujo de escritura continuo gracias a completados cortos y latencia inferior a 100 ms en CPU.
- Redaccion de actas de reunion en herramientas de escritura: tras escribir el titulo de la reunion, el modelo genera vinetas de puntos de agenda o acciones pendientes sin requerir un servidor GPU, en un portatil de oficina.
- Registros de calidad y fabricacion: introduciendo un campo del formulario, el autocompletado sugiere el valor o la estructura habitual, reduciendo el tiempo de entrada manual en puestos sin GPU.
- Integracion en el editor syki: el modelo se descarga con un clic desde la configuracion de la aplicacion y proporciona sugerencias globales sin salir de la aplicacion ni enviar datos a la nube (privacidad 100 % local).
- Autocompletado en entornos aislados o con requisitos de confidencialidad: despliegue offline en portatiles de ondas de mantenimiento, entornos clasificados o fabricas con red restringida, donde los modelos en la nube no son viables.
- Completado de listas de comprobacion y plantillas en documentacion tecnica interna: el modelo reutiliza patrones de encabezado y vinetas para acelerar la redaccion repetitiva en japones.

## Benchmarks y rendimiento

La model card reporta las siguientes metricas de rendimiento, no clasicas tipo MMLU o HumanEval, sino especificas de la tarea de autocompletado:

| Metrica | Resultado (v4.7, 16L+DPO) |
|---|---|
| Latencia de inferencia en CPU (6 hilos) | P50 61,9 ms |
| Tamano del archivo | 177,98 MiB (186 622 784 B) |
| Longitud media de salida | 11,4 caracteres (5,6 tokens) |
| Suite de informes empresariales y de ingenieria (300 prompts) | Media 1,607 / 2,000; 64,7 % aceptables tal cual; 4,0 % rotos |
| Evaluacion general (200 prompts japoneses diversos, CPU 6 hilos) | Puntuacion 0-2 por Qwen3-4B-Instruct-2507 (sin valor global publicado en el fragmento de la ficha) |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo IQ3_XXS ocupa 177,98 MiB, por lo que cabe en memoria de cualquier GPU consumer y en RAM de portatiles sin GPU.
- GPU recomendadas: no se requiere GPU; en caso de usarla, cualquier GPU compatible con llama.cpp (CUDA o Vulkan) es suficiente. No se necesita una A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en cualquier GPU consumer disponible e incluso sin GPU.
- Opciones de despliegue: llama.cpp via llama-server con el endpoint `/v1/completions`, o integracion directa en la aplicacion syki. No se mencionan soporte de vLLM, TGI ni Ollama en la documentacion disponible.
- Latencia estimada: P50 de 61,9 ms con 6 hilos de CPU, 2048 tokens de contexto y cuantizacion IQ3_XXS. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables en la misma categoria; la comparativa se limita a la version anterior del propio modelo.

| Modelo | Cuantizacion | Capas | Tamano | Version | Licencia |
|---|---|---|---|---|---|
| syki-ghost v4.7 (recomendado) | IQ3_XXS imatrix | 16L + DPO | 177,98 MiB | v4.7 | MIT |
| syki-ghost v4.1 | IQ3_XXS imatrix | 12L | 142,00 MiB | v4.1 | MIT |
| syki-ghost v3.1 (legado) | IQ3_XXS imatrix | 16L | 178,21 MiB | v3.1 | MIT |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: al ser un modelo de autocompletado de frases cortas, puede generar plantillas incorrectas o no pertinentes; se recomienda combinar con `temperature: 0.0`, `repeat_penalty: 1.05` y guardas de corte y truncacion.
- Limitaciones de idioma y contexto: solo soporta japones; no se ha validado el rendimiento en castellano ni en otros idiomas. La ventana de contexto practica recomendada es de 2048 tokens.
- Restricciones de licencia: MIT, lo que permite uso comercial sin restricciones adicionales; se recomienda conservar el aviso de copyright y la atribucion del modelo base sbintuitions/sarashina2.2-0.5b.
- Caveat de produccion: el modelo esta afinado especificamente para autocompletado en informes japoneses y listas; fuera de ese dominio su calidad puede degradarse. Requiere el parametro `stop` con el salto de linea doble para evitar generacion de parrafos largos.
- La longitud de salida es corta por diseno; no es apto para tareas generativas extensas.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/youshinh/syki-ghost
- Descarga directa v4.7: https://huggingface.co/youshinh/syki-ghost/resolve/main/syki-ghost-v4.7-IQ3_XXS.gguf
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-0.5b
- Repositorio syki: https://github.com/youshinh/syki
- Product film (EN): https://youtu.be/EKQ3n2gvK8s
- Video de presentacion (JA): https://youtu.be/Oflt-sd5Lps
- Licencia MIT: https://huggingface.co/youshinh/syki-ghost/blob/main/LICENSE
- README en japones: https://huggingface.co/youshinh/syki-ghost/blob/main/README.ja.md
