# Yuukitake/Fukidashi-Gemma4-E2B-VI

## Resumen

Fukidashi-Gemma4-E2B-VI es un modelo de traduccion EN/JA a vietnamita derivado de la familia Gemma 4 en su variante E2B, publicado por Yuukitake en formato GGUF y afinado por QLoRA para la localizacion de dialogos de manga y doujinshi. Hereda la base `llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic`, a su vez derivada de `google/gemma-4-E2B-it`, y se distribuye bajo licencia Apache 2.0.

El nucleo del proyecto es un adaptador LoRA de rango 16 entrenado durante 278 pasos sobre 4.438 pares de dialogo EN/JA a VI auditados, con registro coloquial de scanlation, etiquetas `Lore:` para fijar pronombres y tolerancia a tartamudeos, onomatopeyas y ruido de OCR. El modelo se entrega como GGUF `Q4_K_M` de 3,18 GiB (3,4 GB de archivo), mas un adaptador PEFT independiente de 90,7 MB, disenado para ejecutarse en moviles Android y PC de poca VRAM mediante llama.cpp.

Con 4.628.569.635 parametros declarados en los metadatos del Hub y una huella activa en torno a 1,7 GB de VRAM/RAM, el objetivo declarado es la inferencia local de bajo consumo: el autor reporta 1,3 s a 3,7 s por linea en una CPU de 8 nucleos en Colab. Es relevante como ejemplo de modelo especializado y ligero que sustituye la traduccion generica por un registro idiomatico concreto, y por su politica de contenido sin censura, lo que exige evaluar los riesgos antes de un uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (variante E2B); detalles internos de atencion y capas no disponibles |
| Parametros totales | 4.628.569.635 (metadatos del Hub) |
| Parametros activos | No disponible; no se indica que sea MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M`; adaptador PEFT en punto flotante de 16 bits; otras cuantizaciones no disponibles |
| Idiomas soportados | vietnamita (vi), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Fukidashi-Gemma4-E2B-VI-Q4_K_M.gguf`, 3.416.129.280 B) y adaptador LoRA PEFT (`Fukidashi-Gemma4-E2B-VI-adapter.tar.gz`) |

## Arquitectura y entrenamiento

El modelo parte de `llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic` (Apache 2.0), derivado a su vez de `google/gemma-4-E2B-it`, y anade un ajuste fino QLoRA en 4 bits con `r=16`, `alpha=32`, tasa de aprendizaje `1.5e-4`, una epoca y 278 pasos. La perdida se calcula en entropia cruzada en `fp32` con mascara solo sobre los tokens del asistente, y el autor reporta `nan_skips=0` durante el entrenamiento.

El conjunto de datos de ajuste son 4.438 pares de dialogo EN/JA a VI curados y auditados, con jerga natural de scanlation vietnamita, registro explicito R18, etiquetas `Lore:` que bloquean la eleccion de pronombres y ruido de OCR, tartamudeos y onomatopeyas en el lado de entrada; ademas se deduplico frente a los conjuntos de validacion y evaluacion. La perdida de validacion paso de 4,4921 a 1,0318. El autor recomienda `temperature=0.3`, `top_p=0.9`, `repeat_penalty=1.12`, `--jinja` y `enable_thinking=false`, lo que indica que el modelo base contempla un modo de razonamiento con etiquetas think que aqui se desactiva.

## Capacidades

- Traduccion de conversacion EN a VI y JA a VI orientada a dialogos de manga, con registro coloquial y explicito.
- Control de pronombres por etiquetas `Lore:` incluidas en el prompt (por ejemplo, seleccion de pares de tratamiento como chị/em, anh/em o mày/tao).
- Tolerancia a texto de entrada degradado: tartamudeos marcados, onomatopeyas japonesas y ruido tipico de OCR.
- Generacion de texto conversacional en vietnamita, ingles y japones.
- Modo de razonamiento heredado del modelo base, desactivable con `enable_thinking=false`.
- Ajuste documentado para `llama.cpp` y `llama-server` con plantilla jinja.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni codigo.

## Casos de uso

- Traduccion de dialogos de manga en local en Android: el GGUF `Q4_K_M` de 3,18 GiB y unos 1,7 GB de VRAM/RAM activa permiten ejecutar la traduccion linea a linea desde la aplicacion Fukidashi, con latencias de 1,3 s a 3,7 s por linea en CPU de 8 nucleos.
- Etiquetado y localizacion de doujinshi para escaneadores aficionados: el registro R18 y la jerga de scanlation estan presentes en el conjunto de entrenamiento, lo que reduce la probabilidad de traducciones edulcoradas o formales.
- Post-procesado de OCR en pipelines de traduccion automatica: la resistencia a ruido de OCR y a onomatopeyas evita que los errores de reconocimiento se propaguen a la salida en vietnamita.
- Control consistente de personajes en obras largas: las etiquetas `Lore:` fijan los pronombres y el tratamiento entre personajes, algo que los traductores genericos suelen perder entre capitulos.
- Asistencia en escritorio a editores de scanlation: el adaptador PEFT de 90,7 MB puede cargarse sobre el modelo base en un entorno con GPU para revisiones de tono y correccion de linea, manteniendo trazabilidad frente al GGUF cuantizado.
- Inferencia en entornos sin GPU: el autor documenta ejecucion en CPU de Colab, lo que sirve para prototipos, pruebas automatizadas de regresion de traduccion o lotes pequenos en portatiles modestos.
- Evaluacion comparativa de un modelo compacto sin censura: util para investigar el equilibrio entre censura, calidad de traduccion y tamano en modelos de menos de 5.000 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento publicados son la perdida de validacion del ajuste (4,4921 a 1,0318) y tres salidas de prueba de humo generadas con `llama-server` sobre el GGUF `Q4_K_M`, con tiempos de 3,4 s, 1,3 s y 3,7 s por linea en CPU de 8 nucleos. No hay cifras de MMLU, HumanEval, GSM8K ni de metricas de traduccion como BLEU, chrF o COMET.

## Requisitos de hardware

- VRAM o RAM activa estimada: en torno a 1,7 GB con el GGUF `Q4_K_M` segun el autor; el archivo ocupa 3,18 GiB en disco.
- GPU recomendadas: no se especifican modelos concretos en la documentacion; por tamano, cualquier GPU con mas de 2 GB de VRAM disponible puede alojar el `Q4_K_M`.
- GPU de consumo: el modelo esta disenado para moviles Android y PC de poca VRAM, por lo que cabe en tarjetas de gama baja y media; no se publica una lista de compatibilidad verificada.
- Opciones de despliegue: `llama.cpp` y `llama-server` con la opcion `--jinja`; el adaptador PEFT requiere un entorno con soporte de PEFT sobre el modelo base.
- Latencia y throughput: 1,3 s a 3,7 s por linea en CPU de 8 nucleos en Colab; no hay datos de latencia en GPU ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Fukidashi-Gemma4-E2B-VI | 4.628.569.635 | No disponible | Traduccion EN/JA a VI, manga y doujinshi | Apache 2.0 | GGUF `Q4_K_M` y adaptador PEFT |
| Yuukitake/Fukidashi-Gemma4-E4B-VI | No disponible (GGUF de 4,94 GiB) | No disponible | Traduccion EN/JA a VI con mayor matiz, para PC con 6 GB o mas de VRAM | No disponible | GGUF |
| llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic | No disponible | No disponible | Modelo base sin censura, uso general | Apache 2.0 | No disponible |
| google/gemma-4-E2B-it | No disponible | No disponible | Modelo instructivo general de la familia Gemma 4 | No disponible | No disponible |

La unica comparativa con datos concretos es con el modelo hermano E4B: el autor indica que el E4B ocupa 4,94 GiB y alcanza una perdida de validacion de 2,5254 a 0,8820 frente a 4,4921 a 1,0318 del E2B, a cambio de mas recursos.

## Limitaciones y advertencias

- Alcance de idiomas restringido: solo se documentan vietnamita, ingles y japones; no hay evaluacion en castellano ni en otras lenguas.
- Entrenado exclusivamente para dialogos de manga y doujinshi: es previsible que el rendimiento caiga en texto tecnico, legal, medico o narrativa larga fuera del registro de scanlation.
- Contenido sin censura: el modelo base es una variante "uncensored" y el conjunto de entrenamiento incluye registro R18 explicito, por lo que puede generar contenido sexual explicito o no apto para todos los publicos sin filtros adicionales.
- Riesgo de alucinacion en traduccion: no hay metricas de calidad publicadas y el unico respaldo son tres salidas de prueba de humo, insuficientes para garantizar fidelidad en produccion.
- Longitud de contexto no declarada: se desconoce cuanta historia previa puede mantener el modelo para coherencia entre paginas o capitulos.
- Sesgos potenciales derivados de los datos de scanlation aficionado, con una distribucion de generos y estilos limitada y no auditada en terminos de sesgo de genero o violencia.
- Dos artefactos con distribucion distinta: el GGUF cuantizado en `Q4_K_M` y el adaptador PEFT sin cuantizar pueden ofrecer resultados diferentes, y no hay documentacion sobre esa discrepancia.
- Popularidad practicamente nula en el Hub (0 descargas y 0 likes en el momento de la consulta): no existe validacion independiente de la comunidad.
- Licencia Apache 2.0 permitida para uso comercial, pero el caracter sin censura traslada al integrador la responsabilidad sobre el filtrado de contenido y sobre las politicas de censura de la plataforma destino.
- No se documenta soporte de tool calling ni de integracion con agentes, por lo que no es apto para automatizaciones que requieran llamadas a funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yuukitake/Fukidashi-Gemma4-E2B-VI
- Modelo base: https://huggingface.co/llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic
- Modelo hermano E4B: https://huggingface.co/Yuukitake/Fukidashi-Gemma4-E4B-VI
- Repositorio del proyecto Fukidashi: https://github.com/Yuukitake/fukidashi-mcp
