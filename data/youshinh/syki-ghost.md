# youshinh/syki-ghost

## Resumen

syki-ghost es un modelo de lenguaje compacto especializado en autocompletado inline (ghost text) para japones, desarrollado por youshinh como componente del editor Markdown local-first syki. Se trata de un fine-tuning del modelo base sbintuitions/sarashina2.2-0.5b (MIT), al que se le ha aplicado poda estructurada de capas (de 24 a 16), reduccion del vocabulario japones a 24k tokens, destilacion de conocimiento con datos abiertos y sinteticos, y perdida de verosimilitud negativa (Unlikelihood Loss) para suprimir bucles degenerativos.

El modelo resuelve un problema muy concreto: ofrecer prediccion de texto en japones con latencia practicamente nula en portatiles sin GPU. Con 416,8 millones de parametros totales y un unico fichero GGUF cuantizado en IQ3_XXS de 178 MB, alcanza una latencia P50 de 85 ms en CPU con 4 hilos y un arranque en frio de unos 470 ms, consumiendo alrededor de 300 MB de RAM.

Es relevante porque demuestra que la inferencia local de calidad en un idioma no latino es viable en hardware modesto cuando se combinan poda, destilacion y cuantizacion agresiva con calibracion imatrix. No obstante, su alcance esta deliberadamente acotado: no es un modelo conversacional ni de razonamiento general, sino un motor de prediccion de siguiente fragmento para una aplicacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de sarashina2.2-0.5b, podado de 24 a 16 capas) |
| Parametros totales | 416.851.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (configuracion recomendada en llama-server) |
| Tipos de cuantizacion | IQ3_XXS con imatrix (unico fichero publicado) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/sarashina2.2-0.5b, un transformer decoder-only de 0,5 mil millones de parametros entrenado para japones. Sobre esa base se aplican cuatro transformaciones encadenadas: poda estructurada de capas (24 a 16), recorte del vocabulario japones a 24.000 tokens, destilacion de conocimiento usando exclusivamente datos abiertos y sinteticos, y una funcion de perdida de verosimilitud negativa (Unlikelihood Loss) orientada a penalizar continuaciones repetitivas. El resultado se cuantiza a IQ3_XXS con matriz de importancia (imatrix) para preservar la calidad en un fichero de 178 MB.

El autor declara que todo el proceso (entrenamiento, destilacion y calibracion de la cuantizacion) se realizo con datos 100% abiertos y sinteticos, lo que sostiene la licencia MIT sobre el artefacto resultante. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; el ajuste parece orientado a la tarea de prediccion de continuacion, no a alineamiento conversacional.

## Capacidades

- Prediccion de texto inline (ghost text): genera la continuacion inmediata de un fragmento de texto japones en curso, con un maximo recomendado de 24 tokens y parada en salto de linea.
- Autocompletado en japones para entornos de edicion: disenado para confirmar la sugerencia con la tecla Tab en el editor syki.
- Inferencia en CPU: funciona sin GPU con 4 hilos, lo que habilita su uso en portatiles convencionales.
- Modo determinista: el flujo recomendado usa temperature 0.0 y repeat_penalty 1.05 para eliminar bucles.
- Compatibilidad con endpoints: expone la API `/v1/completions` de llama.cpp, lo que permite integrarlo en cualquier cliente compatible con OpenAI Completions.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido segun la informacion disponible.
- Cobertura multilingue limitada al japones; no se documenta soporte de otros idiomas.

## Casos de uso

- Autocompletado en el editor syki: el escenario principal. El modelo se conecta via `llama-server` en el puerto local 8082 y el editor consulta `/v1/completions` con un retardo de 350 ms tras la ultima pulsacion, mostrando la sugerencia en gris y confirmandola con Tab.
- Escritura de notas y documentacion en japones: al predecir la siguiente frase en un fichero Markdown, reduce pulsaciones en la redaccion de actas, apuntes y borradores tecnicos sin salir del entorno local.
- Entornos con requisitos de privacidad: al ejecutarse 100% en local con ~300 MB de RAM, permite autocompletar textos confidenciales (documentacion interna, notas de reunion, borradores de contratos) sin enviar datos a servidores externos.
- Portatiles sin GPU: con 178 MB de fichero y P50 de 85 ms en CPU de 4 hilos, es adecuado para equipos de gama baja o entornos de escritorio remoto donde no hay aceleracion grafica.
- Redaccion de entradas de diario o bitacoras: la prediccion de continuacion a corto plazo encaja con textos de flujo libre donde el usuario escribe de forma secuencial y desea sugerencias rapidas.
- Integracion en pipelines de edicion propios: cualquier herramienta que consuma la API de Completions de llama.cpp puede usar el modelo como motor de sugerencias, siempre que el caso de uso sea prediccion de texto corto en japones y no generacion larga.
- Prototipado de asistentes de escritura para japones: util como baseline ligero para validar interfaces de ghost text antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 500 prompts (japones y CLI), con llama.cpp b12818, `-ngl 0 -t 4 -c 2048`, temperature 0.0, max_tokens 24 y stop en salto de linea:

| Modo | Tasa limpia | Bucles | Vacios | Truncamiento sin resolver | Latencia CPU 4 hilos |
|---|---|---|---|---|---|
| Modelo crudo (repeat_penalty 1.0, sin postproceso) | 486/500 (97,2%) | 2 (0,4%) | 3 (0,6%) | 5 (1,0%) | P50 85 ms / media 111 ms |
| Con guardas de syki v0.1.2+ (repeat_penalty 1.05 + guarda de bucles y limites) | 494/500 (98,8%) | 0 (0,0%) | 5 (1,0%) | 1 (0,2%) | P50 85 ms / media 111 ms |

Metricas adicionales declaradas: arranque en frio de aproximadamente 470 ms, consumo de memoria en CPU de aproximadamente 300 MB y fichero de 178,21 MB. No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; en GPU, el fichero IQ3_XXS de 178 MB cabe holgadamente en cualquier GPU con 1 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU compatible con CUDA o Vulkan; el autor documenta `-ngl 99` para descarga completa en GPU, sin especificar modelos concretos.
- CPU: funciona con 4 hilos y ~300 MB de RAM; apto para portatiles de 8 GB de RAM.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual, dado el tamano del fichero.
- Opciones de despliegue: llama.cpp (`llama-server`) como opcion documentada; el formato GGUF es compatible con otros runners de llama.cpp, aunque no se detallan configuraciones especificas para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: P50 de 85 ms y media de 111 ms por peticion en CPU de 4 hilos con salida de hasta 24 tokens; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| syki-ghost | 416,8 M (16 capas tras poda) | 2048 | MIT | Autocompletado japones en CPU | GGUF en Hugging Face |
| sbintuitions/sarashina2.2-0.5b | ~0,5 B | no disponible | MIT | Modelo base japones de proposito general | Pesos originales en Hugging Face |
| Modelos de autocompletado multilingue tipo FIM | no disponible | no disponible | variable | Relleno de codigo/texto | variable |

La comparacion directa con alternativas de autocompletado japones no esta disponible en la informacion proporcionada. Frente a su modelo base, syki-ghost sacrifica capacidad general a cambio de latencia y tamano: reduce capas, recorta vocabulario y cuantiza a 3 bits para operar en CPU.

## Limitaciones y advertencias

- Alcance restringido: esta optimizado para prediccion de continuacion corta (hasta 24 tokens) y parada en salto de linea; no es adecuado para generacion larga, dialogo multi-turno ni razonamiento.
- Unico idioma: solo japones; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera deficiente.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al derivar de un modelo japones entrenado con datos abiertos, puede heredar sesgos presentes en esos corpus.
- Alucinacion: aunque la tarea es de prediccion local y el riesgo es menor, el modelo puede generar continuaciones plausibles pero incorrectas; el uso de temperature 0.0 y repeat_penalty 1.05 reduce bucles pero no elimina errores de contenido.
- Tasa de fallo residual: incluso con guardas, un 1,0% de las respuestas quedan vacias y un 0,2% presentan truncamiento sin resolver en la evaluacion del autor.
- Dependencia de la aplicacion: el flujo recomendado asume integracion con syki v0.1.2+ y sus guardas; sin ellas, la tasa de bucles sube al 0,4%.
- Licencia: MIT, permisiva para uso comercial, pero conviene verificar la cadena de atribucion al modelo base sarashina2.2-0.5b, tambien MIT.
- Madurez: el repositorio tiene pocas descargas (396) y likes (2); no hay evidencia de validacion independiente de los benchmarks declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-ghost
- Fichero GGUF: https://huggingface.co/youshinh/syki-ghost/resolve/main/syki-ghost-v3.1-IQ3_XXS.gguf
- Repositorio del editor syki: https://github.com/youshinh/syki
- Ultima release de syki: https://github.com/youshinh/syki/releases/latest
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-0.5b
