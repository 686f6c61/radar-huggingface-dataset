# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit es una cuantizacion de 2,5 bits en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por netprojects (19 de diciembre de 2026) para ejecutarse en Macs con Apple Silicon mediante la libreria mlx-lm. El modelo base es un mixture-of-experts (MoE) de 30.000 millones de parametros totales con unos 3.000 millones activos por token, disenado por NVIDIA para programacion agentica, uso de herramientas y razonamiento, con una ventana de contexto de 1 millon de tokens.

La relevancia de esta version concreta reside en la receta de cuantizacion LayerFit v3, que ajusta el rango de redondeo de cada grupo de pesos segun la importancia de sus entradas en texto de muestra. El resultado ocupa 13,4 GB en disco (13,5 GB de repositorio) y esta pensado para Macs de 24 GB de memoria unificada que necesiten margen adicional para el contexto, frente a la variante de 3 bits (15,2 GB) del mismo autor.

Segun la model card, esta compilacion mantiene el soporte de tool calling en la version estandar de mlx-lm, sin necesidad de codigo remoto, y conserva un 93,7% de coincidencia en el siguiente token sobre respuestas propias del modelo y un 85,8% sobre documentos, con una divergencia KL de 0,046 y 0,142 respectivamente frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts híbrida con capas Mamba y atencion (tipo `nemotron_h`), segun los tags del repositorio |
| Parametros totales | 30B (30.000 millones, segun la model card) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | 2,5 bits ponderada por grupos: 24 de los 46 grupos de pesos de expertos en 3 bits y 22 en 2 bits; atencion, Mamba, expertos compartidos, embeddings y capa de salida en 8 bits; routers y normalizaciones en BF16 |
| Idiomas soportados | No disponible (la informacion del modelo base no detalla la lista de idiomas) |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | MLX safetensors (libreria `mlx`, `mlx-lm`, requiere `custom_code` para `nemotron_h`) |

## Arquitectura y entrenamiento

El modelo base, Nemotron-Labs-Cascade-3-30B-A3B, es un MoE de NVIDIA con 30.000 millones de parametros totales y unos 3.000 millones activos por token, pensado para cargas de programacion agentica, uso de herramientas y razonamiento. Los tags del repositorio indican una arquitectura `nemotron_h` que combina capas Mamba con atencion, y la model card precisa que contiene 23 capas de expertos con 128 expertos cada una, lo que da lugar a 46 grupos de pesos de expertos (dos por capa). La model card de esta derivada no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo original.

La innovacion propia de esta publicacion es LayerFit v3, una receta de cuantizacion post-entrenamiento de NetProjects. En lugar de redondear cada peso de forma aislada, busca el rango de redondeo de cada grupo de pesos usando una medida de la importancia de sus entradas sobre texto de calibracion. En un MoE con 128 expertos por capa, cada experto se redondea con el texto que realmente se enruta hacia el, y se elige el redondeo que mas se aproxima al original en texto reservado. El conjunto de calibracion mezcla respuestas del propio modelo, texto general, codigo y varios idiomas, e incluye el conjunto de calibracion de oMLX (Apache-2.0). La asignacion de 3 o 2 bits a cada uno de los 46 grupos de expertos se decidio comparando varias particiones sobre texto de practica independiente; la receta completa figura en `layerfit-recipe.json` del repositorio. Segun el autor, a igual tamano esta receta reduce la KL de 0,095 a 0,046 sobre respuestas propias y de 0,218 a 0,142 sobre documentos, en comparacion con el redondeo independiente por peso.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`, etiquetas `conversational`).
- Razonamiento y resolucion de problemas, segun los tags del repositorio y el enfoque declarado del modelo base.
- Soporte de tool calling y function calling; la model card afirma explicitamente que las llamadas a herramientas funcionan en esta compilacion.
- Flujos agenticos y razonamiento multi-paso, dado el diseno del modelo base para programacion agentica y uso de herramientas.
- Ventana de contexto de hasta 1 millon de tokens, adecuada para documentos extensos y conversaciones de muchas vueltas.
- Capacidad multilingue: el conjunto de calibracion incluye varios idiomas, pero no se publica la lista oficial de idiomas soportados ni evaluaciones por idioma.
- Ejecucion nativa en Apple Silicon mediante MLX y mlx-lm, con soporte de cuantizacion despareja por capas.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo en un entorno totalmente local sobre mlx-lm, sin enviar codigo a la nube, aprovechando su entrenamiento orientado a programacion agentica y su soporte de tool calling para ejecutar comandos o consultar archivos.
- Agente de automatizacion con herramientas: al conservar las llamadas a herramientas en una compilacion de 13,4 GB, resulta viable montar agentes multi-paso (busqueda, ejecucion de scripts, edicion de ficheros) en un Mac de 24 GB sin depender de servicios externos.
- Analisis de documentos largos: los 1M tokens de contexto permiten cargar repositorios completos, expedientes o libros tecnicos y hacer preguntas sobre ellos; la variante de 2,5 bits deja mas memoria para la cache KV que la de 3 bits, que es justamente el motivo que el autor da para elegirla.
- Atencion al cliente o chat multi-turno: el modelo gestiona conversaciones largas con historial extenso gracias a la ventana de 1M tokens, y su formato conversacional permite integrarlo en un backend local con mlx-lm.
- Prototipado e investigacion en Apple Silicon: investigadores que necesiten evaluar un MoE de 30B/3B activos en un portatil pueden usar esta compilacion para experimentos de prompting, comparativas de cuantizacion o pruebas de agentes sin acceso a GPU dedicadas.
- Razonamiento asistido con verificacion intermedia: el modelo base esta orientado al razonamiento; en tareas de matematicas o logica se puede usar con decodificacion por pasos, teniendo presente la perdida de precision propia de 2,5 bits (47/50 en GSM8K segun las pruebas del autor).
- Pipelines de privacidad estricta: al ejecutarse enteramente en local con MLX, encaja en escenarios con datos sensibles donde no se permite inferencia en servidores remotos.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del propio autor de la cuantizacion sobre fidelidad respecto al modelo original, no resultados de benchmarks publicos del modelo base. La tabla siguiente reproduce las filas relevantes de la model card:

| Compilacion | Tamano | Mismo siguiente token, respuestas propias | Mismo siguiente token, documentos | KL respuestas propias | KL documentos | GSM8K (50 preguntas) | Memoria pico en estas pruebas |
|---|---|---|---|---|---|---|---|
| LayerFit 8-bit | 33,6 GB | 97,8% | 95,1% | 0,0058 | 0,0155 | 47/50 | 35,5 GB |
| LayerFit 6-bit | 26,2 GB | 97,8% | 94,5% | 0,006 | 0,019 | 47/50 | 28,2 GB |
| LayerFit 4-bit | 18,9 GB | 96,7% | 92,2% | 0,012 | 0,040 | 46/50 | 20,8 GB |
| LayerFit 3-bit | 15,2 GB | 95,2% | 88,9% | 0,026 | 0,083 | 47/50 | 17,2 GB |
| LayerFit 2.5-bit (esta compilacion) | 13,4 GB | 93,7% | 85,8% | 0,046 | 0,142 | 47/50 | 15,4 GB |
| Plain 2.5-bit, mismo tamano | 13,4 GB | 90,8% | 82,0% | 0,095 | 0,218 | 46/50 | 15,4 GB |
| LayerFit TCQ 2.5-bit (`--trust-remote-code`) | 11,4 GB | 94,1% | 86,8% | 0,036 | 0,114 | 47/50 | 13,5 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval u otros) del modelo base en la informacion disponible. Las cifras de GSM8K de la tabla corresponden a una prueba propia del autor con 50 preguntas, no a la evaluacion oficial del benchmark.

## Requisitos de hardware

- VRAM/memoria unificada estimada: la model card situa esta compilacion para Macs con 24 GB de memoria unificada "con mas margen para el contexto"; la memoria pico medida por el autor en sus pruebas es de 15,4 GB.
- GPU recomendadas: el modelo esta empaquetado exclusivamente para Apple Silicon (MLX); no se proporcionan datos para GPU NVIDIA o AMD. Para otras plataformas, el autor remite a ficheros GGUF en `netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF`.
- Cabe en GPU de consumo: requiere hardware Apple Silicon; segun la tabla del autor, encaja desde equipos de 24 GB. Para 18 GB existe la variante LayerFit 2-bit (11,5 GB) y para 16 GB con prompts cortos la TCQ 1.75-bit (9,1 GB).
- Opciones de despliegue: mlx-lm estandar (sin `--trust-remote-code` en esta variante); la libreria indicada en el repositorio es `mlx`.
- Latencia y throughput: no disponibles en la documentacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Enfoque | Fidelidad declarada | Contexto | Licencia |
|---|---|---|---|---|---|
| LayerFit MLX 2.5-bit (esta compilacion) | 13,4 GB | Cuantizacion ponderada LayerFit v3 en MLX | 93,7% / 85,8% coincidencia siguiente token; KL 0,046 / 0,142 | 1M | OpenMDW 1.1 |
| Plain MLX 2.5-bit (mismo autor) | 13,4 GB | Cuantizacion uniforme de 2,5 bits | 90,8% / 82,0% coincidencia; KL 0,095 / 0,218 | 1M | OpenMDW 1.1 |
| LayerFit TCQ MLX 2.5-bit (mismo autor) | 11,4 GB | LayerFit con TCQ, requiere `--trust-remote-code` | 94,1% / 86,8% coincidencia; KL 0,036 / 0,114 | 1M | OpenMDW 1.1 |
| LayerFit MLX 3-bit (mismo autor) | 15,2 GB | LayerFit v3 en MLX | 95,2% / 88,9% coincidencia; KL 0,026 / 0,083 | 1M | OpenMDW 1.1 |
| GGUF del mismo modelo (mismo autor) | No disponible | Formato GGUF para llama.cpp | No disponible | 1M (modelo base) | OpenMDW 1.1 |

Como alternativas cuantizadas por terceros para el mismo modelo base, la model card menciona las compilaciones publicas de dsif2012 (oQ8e, oQ6e, oQ4e) y de masaomi346 (oQ3.5e), con tamanos de 33,6 GB, 26,2 GB, 18,9 GB y 15,2 GB respectivamente y cifras de fidelidad comparables a las de LayerFit en igual tamano. Esta compilacion de 2,5 bits no tiene par directo entre esas publicaciones en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion de 2,5 bits introduce perdida mensurable de calidad: la coincidencia del siguiente token baja al 93,7% en respuestas propias y al 85,8% en documentos, con KL de 0,046 y 0,142, frente a valores de 0,0058 y 0,0155 en la variante de 8 bits. Para tareas sensibles a fidelidad conviene valorar las variantes de 3, 4 o 6 bits.
- La propia prueba de GSM8K con 50 preguntas (47/50) no es una evaluacion oficial y su tamano muestral es limitado.
- Riesgo de alucinacion: no se dispone de tasas medidas de alucinacion; los modelos cuantizados agresivamente tienden a degradar la consistencia factual, especialmente en contextos muy largos.
- El modelo es una derivada cuantizada no oficial de NVIDIA, publicada por un tercero (netprojects); los resultados y el mantenimiento dependen de ese autor.
- Restricciones de licencia: OpenMDW 1.1 (`license: other`) con enlace a https://openmdw.ai/license/1-1/; conviene revisar los terminos antes de uso comercial, ya que la model card no detalla condiciones adicionales.
- El repositorio usa `custom_code` y `nemotron_h`: la ejecucion depende de la version de mlx-lm compatible con ese tipo de arquitectura; las variantes TCQ del mismo autor requieren ademas `--trust-remote-code`.
- Solo Apple Silicon: no es directamente utilizable en GPU NVIDIA ni AMD sin convertir a otro formato.
- Idiomas soportados no declarados: aunque el calibrado incluye varios idiomas, no hay evaluaciones por idioma que garanticen un rendimiento homogeneo.
- La model card advierte que el recuento de parametros no esta verificado y no deben inferirse tamanos de pesos o VRAM a partir de el.
- No se proporcionan datos de latencia ni throughput, ni documentacion detallada de los datos de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibracion oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Variante LayerFit 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit
- Variante LayerFit 6-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit
- Variante LayerFit 4-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- Variante LayerFit 3-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Variante LayerFit TCQ 2.5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- Variante LayerFit 2-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Variante LayerFit TCQ 1.75-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- Ficheros GGUF del mismo modelo: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Compilaciones de terceros mencionadas: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e , https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e , https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e , https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
- Catalogo de compilaciones del autor para Mac: https://huggingface.co/netprojects
