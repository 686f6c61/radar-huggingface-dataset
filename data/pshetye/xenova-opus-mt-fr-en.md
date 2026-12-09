# pshetye/Xenova-opus-mt-fr-en

## Resumen

`pshetye/Xenova-opus-mt-fr-en` es una copia sin modificaciones del modelo `Xenova/opus-mt-fr-en`, una version en formato ONNX del modelo de traduccion automatica MarianMT de Helsinki-NLP (OPUS-MT) para el par de idiomas frances-ingles. El repositorio lo mantiene el usuario `pshetye` con el unico proposito de servir como espejo estable para la plataforma TinyBench.Tools, que verifica la integridad de cada fichero mediante SHA-256 antes de descargarlo. No introduce ningun cambio en pesos, tokenizador ni configuracion respecto al original.

El modelo subyacente pertenece a la familia OPUS-MT, desarrollada por el grupo Language Technology de la Universidad de Helsinki, y constituye una de las referencias mas utilizadas para traduccion neuronal de codigo abierto en pares de idiomas europeos. Se trata de una arquitectura transformer encoder-decoder de tipo Marian, con un tamano muy reducido (del orden de decenas de millones de parametros) y pesos ya cuantizados a int8 en formato ONNX, lo que lo hace apto para inferencia en CPU y en entornos con recursos muy limitados.

Su relevancia actual es practica: ofrece traduccion frances-ingles de calidad razonable en un paquete de aproximadamente 100 MB, ejecutable en navegador mediante Transformers.js o en servidores modestos, sin dependencia de APIs externas. Para desarrolladores que necesitan un componente de traduccion ligero, reproducible y con licencia permisiva, este espejo resulta util por su trazabilidad criptografica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT) |
| Parametros totales | no disponible (no declarado en la model card; el tamano de los ficheros ONNX cuantizados sugiere del orden de decenas de millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ficheros `quantized.onnx`) |
| Idiomas soportados | frances (origen) e ingles (destino) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es MarianMT, un transformer encoder-decoder con atencion multi-cabeza estandar, disenado especificamente para traduccion automatica neuronal. El modelo original de Helsinki-NLP se entreno sobre corpus paralelos del proyecto OPUS, aunque la model card de este espejo no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO (no disponible). Lo que si se documenta es el proceso de conversion: los pesos originales se exportaron a ONNX y se cuantizaron a int8 para reducir el tamano y acelerar la inferencia, dando lugar a los dos ficheros principales (encoder de ~50 MB y decoder fusionado de ~57 MB).

La innovacion tecnica relevante aqui no esta en el modelo sino en el empaquetado: el decoder se exporta como `decoder_model_merged`, una variante que fusiona las pasadas de prefill y decodificacion para simplificar el grafo ONNX y facilitar la ejecucion en runtime web (Transformers.js). El repositorio, ademas, aplica verificacion SHA-256 por fichero, lo que anade garantias de reproducibilidad ausentes en muchas distribuciones de modelos.

## Capacidades

- Traduccion de texto de frances a ingles, unica direccion soportada.
- Generacion de texto secuencia a secuencia con decodificacion autoregresiva.
- Inferencia en CPU y en navegador gracias al formato ONNX cuantizado.
- Ejecucion offline una vez descargados los pesos.
- Integracion con Transformers.js y con runtimes ONNX Runtime.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al par fr-en; no traduce otros idiomas.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede convertir manuales, READMEs o articulos escritos en frances a ingles dentro de un pipeline de publicacion, con la ventaja de ejecutarse localmente y sin coste por token.
- Preprocesado de datos para NLP: util para normalizar corpus franceses a ingles antes de alimentar otros modelos o indices de busqueda, gracias a su bajo coste computacional.
- Traduccion en el navegador: mediante Transformers.js y los ficheros ONNX, se puede ofrecer traduccion fr-en en una aplicacion web sin enviar texto a servidores externos, lo que mejora la privacidad.
- Subtitulado y transcripcion: integrado en un pipeline que transcribe audio frances, el modelo traduce las lineas al ingles para generar subtitulos bilingues.
- Atencion al cliente en entornos con recursos limitados: para organizaciones que reciben mensajes en frances y necesitan respuestas o resumenes en ingles, el modelo cabe en un contenedor pequeno y se despliega en CPU.
- Investigacion en traduccion automatica: sirve como linea base ligera para experimentos de evaluacion o destilacion, al ser reproducible por hash y de licencia permisiva.
- Prototipado rapido en entornos edge: su tamano reducido permite incluirlo en dispositivos con poca memoria (Raspberry Pi, contenedores serverless) para tareas de traduccion puntual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en GPU; el modelo esta pensado para CPU. En memoria RAM, los pesos cuantizados ocupan aproximadamente 110 MB en total.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna. En GPU, funcionaria en cualquier tarjeta con ONNX Runtime, pero no aporta ventaja significativa.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque su uso tipico es CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS), Transformers.js en navegador, y servidores ligeros que carguen los ficheros ONNX directamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| pshetye/Xenova-opus-mt-fr-en (este) | no disponible (decenas de millones) | no disponible | fr-en | Apache-2.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-fr-en | no disponible (decenas de millones) | no disponible | fr-en | Apache-2.0 | PyTorch safetensors/bin |
| Xenova/opus-mt-fr-en | no disponible (decenas de millones) | no disponible | fr-en | Apache-2.0 | ONNX int8 |
| Facebook NLLB-200 (distilled 600M) | 600 M | no disponible | 200 idiomas | CC-BY-NC-4.0 | PyTorch safetensors |

El modelo es funcionalmente identico a `Xenova/opus-mt-fr-en` y equivalente en calidad a `Helsinki-NLP/opus-mt-fr-en` (mismos pesos, distinto empaquetado). Frente a NLLB-200, ofrece menor cobertura idiomatica pero licencia comercial permisiva y un tamano mucho menor.

## Limitaciones y advertencias

- Solo traduce frances a ingles; no soporta la direccion inversa ni otros pares.
- Al ser un modelo Marian de pequeno tamano, la calidad en textos especializados (juridico, medico, tecnico muy especifico) puede ser inferior a la de modelos grandes.
- Riesgo de alucinacion y de traducciones literales en frases idiomaticas o con ambiguedad.
- No dispone de mecanismos de seguridad ni filtros de contenido; puede reproducir sesgos presentes en los corpus OPUS de entrenamiento.
- La model card no documenta la composicion del dataset ni los sesgos conocidos; se desconoce el detalle.
- Licencia Apache-2.0, permisiva para uso comercial, pero conviene conservar el aviso de licencia y el contenido de la carpeta `original/`.
- El repositorio es un espejo de terceros; para produccion se recomienda verificar el SHA-256 de cada fichero o usar el original de Xenova.
- No apto para tareas generativas generales, razonamiento, codigo ni dialogo.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/pshetye/Xenova-opus-mt-fr-en
- Modelo original en Hugging Face: https://huggingface.co/Xenova/opus-mt-fr-en
- Revision original referenciada: https://huggingface.co/Xenova/opus-mt-fr-en/tree/6b166a182780e118c997879d0ad5be4b53671644
- Modelo OPUS-MT de Helsinki-NLP: https://huggingface.co/Helsinki-NLP/opus-mt-fr-en
- Plataforma TinyBench: https://tinybench.tools
- Repositorio Marian (Marian NMT): https://github.com/marian-nmt/marian
- Transformers.js: https://github.com/huggingface/transformers.js
