# Turnitout/ai-vs-human-text-detector-modernbert

## Resumen

El modelo `Turnitout/ai-vs-human-text-detector-modernbert` es un clasificador binario de texto especializado en distinguir entre texto escrito por humanos (etiqueta 0) y texto generado por IA (etiqueta 1). Se trata de un fine-tuning de `answerdotai/ModernBERT-base`, un transformer encoder con soporte para longitudes de contexto de hasta 1024 tokens, que el autor ha entrenado sobre aproximadamente 41.319 muestras balanceadas procedentes de los corpus PERSUADE 2.0, DAIGT, RAID y MAGE.

El modelo resuelve un problema creciente en entornos educativos, editoriales y de moderacion de contenido: la deteccion automatizada de texto sintetico. Su relevancia practica radica en dos factores: por un lado, declara una precision de validacion de 0,9947 sobre el conjunto de evaluacion; por otro, se distribuye en formatos ligeros (ONNX cuantizado de 143,6 MB) y con soporte para `transformers.js`, lo que permite ejecutarlo en el navegador o en entornos sin GPU dedicada.

El repositorio ocupa 2,2 GB e incluye pesos en `safetensors` y variantes ONNX. El modelo base tiene 149.606.402 parametros y esta orientado exclusivamente al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 149.606.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (MAX_LENGTH) |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`, 143,6 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer de la familia ModernBERT que incorpora mejoras como atencion con rotacion posicional (RoPE), alternancia de capas de atencion global y local, y un entrenamiento optimizado para contextos largos. El fine-tuning se ha realizado como tarea de clasificacion de secuencia (`text-classification`) con dos clases: 0 para texto humano y 1 para texto generado por IA.

El conjunto de entrenamiento declarado comprende aproximadamente 41.319 muestras balanceadas, combinando PERSUADE 2.0 (ensayos estudiantiles anteriores a 2022, es decir, presumiblemente humanos), DAIGT (ensayos estudiantiles generados por IA), RAID y MAGE. No se detallan en la informacion disponible el numero de tokens totales, la composicion exacta por fuente, ni si se aplicaron tecnicas de RLHF, DPO o aumento de datos. El autor reporta una validacion de 0,9947 de accuracy y una prueba de cordura sobre texto humano ESL con resultado `[0.0, 0.0]` (0,0 % de falsos positivos en esa muestra).

## Capacidades

- Clasificacion binaria de texto: distingue entre texto humano (0) y texto generado por IA (1).
- Procesamiento de secuencias de hasta 1024 tokens, adecuado para ensayos, articulos y parrafos extensos.
- Ejecucion en navegador y entornos ligeros mediante `transformers.js` y ONNX.
- Inferencia en CPU sin necesidad de GPU gracias a la variante cuantizada.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente: es exclusivamente un clasificador.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Deteccion de ensayos generados por IA en plataformas educativas: el modelo puede clasificar redacciones de hasta 1024 tokens y marcar aquellas con alta probabilidad de ser sinteticas, integrándose en el flujo de correccion como primera senal de alerta.
- Moderacion de contenido en foros y comunidades: permite filtrar automaticamente publicaciones sospechosas de ser generadas masivamente por bots antes de que lleguen a revision humana.
- Verificacion editorial en medios digitales: como paso previo a la publicacion de articulos de colaboradores externos, el clasificador puede señalar textos con patrones de generacion automatica.
- Analisis de datasets para investigacion: util para auditar corpus y estimar la proporcion de texto sintetico en conjuntos de datos antes de usarlos en entrenamiento.
- Clasificacion en el navegador mediante `transformers.js`: la variante ONNX cuantizada (143,6 MB) permite ofrecer una herramienta de deteccion en una aplicacion web sin enviar el texto a un servidor.
- Filtrado en pipelines de datos: integrable como etapa de preprocesado en pipelines que reciben texto de fuentes mixtas y necesitan separar contenido humano de contenido generado.
- Pruebas de robustez de sistemas de deteccion: como baseline para comparar con otros clasificadores o para evaluar la evasion de detectores con texto parafraseado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation accuracy | 0,9947 |
| ESL human sanity check | 0,0 % (avg) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene ~150 M de parametros; en FP32 ocupa aproximadamente 600 MB y en FP16 unos 300 MB. La variante ONNX cuantizada pesa 143,6 MB y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es mas que suficiente; tambien funciona en CPU sin problemas para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y en CPU.
- Opciones de despliegue: `transformers.js` (navegador y Node.js), ONNX Runtime, y la libreria `transformers` de Hugging Face con los pesos `safetensors`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo y la longitud maxima de 1024 tokens, se espera inferencia en decenas de milisegundos en GPU y en cientos de milisegundos en CPU, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turnitout/ai-vs-human-text-detector-modernbert | 149,6 M | 1024 | Clasificacion IA vs humano (en) | MIT | Hugging Face, ONNX, transformers.js |
| answerdotai/ModernBERT-base | 149,6 M | 8192 | Encoder base (multiproposito) | MIT | Hugging Face |
| Detectores tipo RoBERTa fine-tuned para IA detection | ~125 M | 512 | Clasificacion IA vs humano | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento con otros detectores en la informacion proporcionada. La principal diferencia frente al modelo base es que este ultimo no esta entrenado para la tarea de deteccion, mientras que el fine-tuning de Turnitout si lo esta. Frente a clasificadores basados en RoBERTa, ModernBERT ofrece un contexto mayor (1024 frente a 512 tokens) y mejor soporte para secuencias largas.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles: el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea pobre.
- La accuracy de 0,9947 corresponde al conjunto de validacion del autor; no hay evaluacion independiente publicada, por lo que puede existir sobreajuste a los corpus de entrenamiento (PERSUADE 2.0, DAIGT, RAID, MAGE).
- Riesgo de falsos positivos en textos humanos con estilo muy formal, repetitivo o generado por asistentes de escritura; la prueba ESL reporta 0,0 % en una muestra concreta, pero no es una garantia general.
- Riesgo de falsos negativos frente a texto generado por modelos mas recientes o con parafraseo humano, dado que el corpus de entrenamiento puede no cubrir las ultimas generaciones de LLM.
- La deteccion de IA no es una prueba concluyente: no debe usarse como unica evidencia en decisiones academicas o disciplinarias.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales conocidas.
- El repositorio ocupa 2,2 GB, aunque la variante ONNX cuantizada es mucho mas ligera (143,6 MB).
- No se documentan sesgos especificos, pero al entrenarse sobre ensayos estudiantiles puede estar sesgado hacia ese dominio y estilo de escritura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Turnitout/ai-vs-human-text-detector-modernbert
- Demo web (Space): https://huggingface.co/spaces/Turnitout/ai-vs-human-text-detector
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
