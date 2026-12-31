# youyouyouyou/syki-ghost

## Resumen

syki-ghost es un modelo de autocompletado inline en japones (ghost text) derivado mediante fine-tuning de sbintuitions/sarashina2.2-0.5b, un modelo base de 0,5 mil millones de parametros con licencia MIT. Lo desarrolla el autor youyouyouyou (youshinh) como componente del proyecto syki, una herramienta de escritorio cuyo objetivo es ofrecer sugerencias de texto concisas mientras el usuario escribe, aceptables con la tecla Tab y ejecutables completamente en local sobre CPU.

El modelo no esta disenado para generacion conversacional ni razonamiento general, sino para predecir la siguiente frase corta o linea estructurada de informe en japones (informes de incidencias, actualizaciones de progreso, actas, especificaciones, registros de calidad). Para ello se ha comprimido el modelo base mediante poda estructural de capas (de 24 a 16 capas), recorte del vocabulario japones a 24.576 tokens y cuantizacion IQ3_XXS con matriz de importancia (imatrix), lo que reduce el fichero a 177,98 MiB.

Su relevancia actual radica en la combinacion de latencia muy baja en CPU (P50 de 61,9 ms con 6 hilos), tamano minimo y funcionamiento 100 % offline, lo que permite integrar autocompletado con un modelo de lenguaje en portatiles sin GPU discreta sin comprometer la privacidad de los datos del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de sarashina2.2-0.5b, podado de 24 a 16 capas) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el modelo base es de 0,5 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (valor usado en los comandos de ejemplo de llama-server) |
| Tipos de cuantizacion | IQ3_XXS con imatrix |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

syki-ghost parte de sbintuitions/sarashina2.2-0.5b, un transformer decoder-only de 0,5 B de parametros. Sobre ese modelo se aplica una poda estructurada de capas (de 24 a 16 capas en la version v4.7) y un recorte del vocabulario japones a 24.576 tokens, con el objetivo de reducir el coste computacional y el tamano del fichero manteniendo la calidad en la tarea de autocompletado. La cuantizacion final es IQ3_XXS con matriz de importancia (imatrix), que produce un GGUF de 177,98 MiB.

El entrenamiento se realizo con datos 100 % abiertos y sinteticos, mediante destilacion, Unlikelihood Loss y DPO orientado a la alineacion temprana de EOS. Este ultimo paso es clave para la tarea: fuerza al modelo a terminar las sugerencias de forma concisa (media de 11,4 caracteres, 5,6 tokens) en lugar de generar parrafos completos. La version v4.7 esta especificamente ajustada para informes empresariales y de ingenieria en japones (informes de incidencias, actas de reunion, especificaciones, registros de fabricacion y calidad) y para completar listas de vinetas justo despues de un encabezado.

## Capacidades

- Autocompletado inline en japones (ghost text): predice la siguiente frase corta o linea estructurada mientras el usuario escribe.
- Generacion concisa: media de 11,4 caracteres (5,6 tokens) por sugerencia, con tendencia a terminar pronto gracias al entrenamiento con DPO de alineacion temprana de EOS.
- Plantillas de vinetas y lineas de informe estructuradas, especialmente tras encabezados Markdown.
- Dominio especializado en informes empresariales y de ingenieria: incidencias, progreso, actas, especificaciones, registros de calidad y fabricacion.
- Inferencia 100 % local y offline sobre CPU, sin necesidad de GPU discreta.
- Compatible con la API /v1/completions de llama-server (endpoints compatibles).
- No dispone de tool calling, modo de razonamiento, vision, audio ni capacidades de agente multi-paso; el modelo esta orientado exclusivamente a completado de texto.

## Casos de uso

- Autocompletado en editores de texto y notas: integrado en la aplicacion syki, el modelo sugiere la continuacion de la frase en gris y el usuario la acepta con Tab. Su latencia de 61,9 ms en CPU evita interrumpir el flujo de escritura.
- Redaccion de informes de incidencias en japones: tras escribir el encabezado "## 障害報告書", el modelo completa lineas de plantilla (causa, impacto, accion correctiva) gracias a su ajuste especifico en informes empresariales.
- Actas de reunion y actualizaciones de progreso: el modelo genera vinetas concisas a partir de un encabezado, util en herramientas internas donde el usuario solo necesita esbozar la estructura.
- Registros de fabricacion y calidad: en entornos industriales japoneses, el autocompletado de campos repetitivos acelera la cumplimentacion de formularios sin enviar datos a la nube.
- Asistentes de escritura en portatiles sin GPU: al ocupar 177,98 MiB y ejecutarse con llama-server en CPU con 6 hilos, puede empaquetarse en aplicaciones de escritorio para equipos de gama baja.
- Entornos con requisitos estrictos de privacidad: al ser 100 % offline y con licencia MIT, es adecuado para empresas que no pueden enviar texto a APIs externas.
- Prototipado de funciones de autocompletado: sirve como referencia ligera para evaluar experiencias de ghost text antes de invertir en modelos mayores.

## Benchmarks y rendimiento

| Metrica | Resultado (v4.7, 16L+DPO) |
|---|---|
| Velocidad de inferencia en CPU (6 hilos) | P50 61,9 ms |
| Tamano del fichero | 177,98 MiB (186.622.784 B) |
| Longitud media de salida | 11,4 caracteres (5,6 tokens) |
| Suite de informes empresariales y de ingenieria (300 prompts) | Media 1,607 / 2,000 (64,7 % listas para aceptar, 4,0 % rotas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero IQ3_XXS ocupa 177,98 MiB y puede ejecutarse integramente en CPU con llama-server (-ngl 0).
- GPU recomendadas: no son necesarias; opcionalmente puede acelerarse con Vulkan o CUDA usando -ngl 99.
- Cabe en cualquier GPU de consumo, aunque su diseno esta orientado a CPU.
- Opciones de despliegue: llama.cpp (llama-server con endpoint /v1/completions), aplicacion syki (descarga integrada desde Ajustes), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: P50 de 61,9 ms con 6 hilos en CPU para la version v4.7; no se dispone de datos de throughput en GPU.
- Configuracion recomendada: temperatura 0.0, repeat_penalty 1.05, max_tokens 24, contexto 2048 y stop en doble salto de linea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syki-ghost v4.7 | Base 0,5 B (podado a 16 capas) | 2048 tokens | Autocompletado japones en CPU | MIT | GGUF en Hugging Face |
| sbintuitions/sarashina2.2-0.5b | 0,5 B | No disponible | LLM japones generalista | MIT | Hugging Face |
| syki-ghost v4.1 | Base 0,5 B (12 capas) | No disponible | Autocompletado japones, version anterior | MIT | GGUF en Hugging Face (142 MiB) |

No se dispone de datos de benchmarks comparativos con otros modelos de autocompletado en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta japones; no esta entrenado para otros idiomas.
- Esta especializado en autocompletado corto y en dominios de informes empresariales y de ingenieria; no es adecuado para generacion larga, conversacion ni razonamiento general.
- Riesgo de alucinacion en contenidos factuales: al ser un modelo de 0,5 B podado y cuantizado a IQ3_XXS, la fidelidad de datos concretos no esta garantizada.
- La cuantizacion agresiva IQ3_XXS puede degradar la calidad respecto al modelo base en tareas fuera de su dominio.
- La poda de capas (24 a 16) reduce la capacidad del modelo; el rendimiento fuera de la tarea de autocompletado no esta documentado.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse requisitos de VRAM a partir de el.
- Requiere ajustar los parametros de muestreo (temperatura 0.0, repeat_penalty 1.05, stop en doble salto de linea) para evitar bucles y generacion excesiva.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base y los datos de entrenamiento son responsabilidad del usuario verificar su procedencia en despliegues criticos.

## Enlaces

- Hugging Face: https://huggingface.co/youyouyouyou/syki-ghost
- Repositorio del proyecto syki: https://github.com/youshinh/syki
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-0.5b
- Video de presentacion (EN): https://youtu.be/EKQ3n2gvK8s
- Video de presentacion (JA): https://youtu.be/Oflt-sd5Lps
- Descarga directa v4.7: https://huggingface.co/youshinh/syki-ghost/resolve/main/syki-ghost-v4.7-IQ3_XXS.gguf
