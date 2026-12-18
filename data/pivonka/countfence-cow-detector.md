# pivonka/countfence-cow-detector

## Resumen

Countfence cow detector es un modelo de deteccion de objetos basado en Faster R-CNN con backbone ResNet-50 y FPN (R50-FPN), desarrollado por el usuario pivonka. Su particularidad es que fue entrenado exclusivamente con imagenes sinteticas generadas por un simulador de dron sobre un rancho en Unreal Engine, con etiquetas exactas, sin utilizar ninguna imagen real durante el entrenamiento. El modelo detecta ganado vacuno en fotogramas aereos de dron y se distribuye como un ensemble de tres semillas del mismo recipe.

El modelo parte de una cabeza de dos clases inicializada desde la fila "cow" de COCO y se publica en el repositorio de Hugging Face con un tamano aproximado de 0,5 GB. Incluye codigo auxiliar para inferencia y fusion del ensemble. Su relevancia radica en demostrar un pipeline de entrenamiento puramente sintetico para deteccion en dominios donde la anotacion real es costosa, aunque con limitaciones significativas de precision en conteo.

No dispone de idiomas, parametros de contexto ni capacidades de lenguaje: es un detector visual, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNet-50 y FPN (R50-FPN, torchvision) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | other |
| Formato de pesos | PyTorch (.pt): v5b_seed0.pt, v5b_seed1.pt, v5b_seed2.pt |

## Arquitectura y entrenamiento

El modelo emplea Faster R-CNN con backbone ResNet-50 y Feature Pyramid Network, implementado en torchvision. La cabeza de deteccion tiene dos clases y se inicializa desde la fila correspondiente a "cow" de los pesos preentrenados en COCO. Se entrenaron tres semillas independientes del mismo recipe (v5b_seed0, v5b_seed1, v5b_seed2) que se usan como ensemble mediante fusion de cajas a IoU 0,55, puntuacion igual a la suma de scores dividida entre 3, y umbral de score >= 0,8. El umbral se selecciono exclusivamente sobre conjuntos de ajuste del simulador.

El entrenamiento se realizo unicamente con imagenes renderizadas por un simulador de dron sobre un rancho en Unreal Engine, con etiquetas exactas y sin imagenes reales. No se dispone de informacion sobre el numero de imagenes sinteticas, la composicion del dataset, ni sobre tecnicas de aumento de datos o regularizacion empleadas. La evaluacion se realizo con escala de inferencia 0,5 sobre fotogramas de dron de 4000x3000 pixeles.

## Capacidades

- Deteccion de ganado vacuno en imagenes aereas capturadas por dron.
- Deteccion de objetos en dos clases (cabeza de dos clases inicializada desde COCO cow).
- Inferencia sobre fotogramas de alta resolucion (4000x3000) a escala 0,5.
- Fusion de ensemble de tres modelos para mejorar la robustez del conteo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Conteo aproximado de ganado en vuelos de dron: el ensemble puede estimar el numero de vacas en fotogramas aereos con un margen de +-1 vaca en aproximadamente el 72% de los fotogramas de vuelos reales no vistos, lo que resulta util para inventarios aproximados y monitorizacion de rebanos.
- Monitorizacion de pastos y rotacion de ganado: integrado en un pipeline de procesamiento de imagenes de dron, permite estimar la ocupacion de parcelas a lo largo del tiempo sin necesidad de anotacion manual.
- Generacion de datos sinteticos como base para entrenamiento: el propio enfoque de entrenamiento con simulador Unreal Engine sirve como referencia para equipos que quieran construir detectores en dominios con escasez de datos reales etiquetados.
- Deteccion preliminar en imagenes de alta resolucion: al evaluarse a escala 0,5 sobre fotogramas de 4000x3000, puede emplearse como primer filtro para localizar regiones con ganado antes de un analisis mas fino.
- Investigacion en sim-to-real para vision por computador: el modelo y su codigo (det_core.py, predict_coco.py, ens_eval.py) permiten reproducir y estudiar la brecha entre datos sinteticos y vuelos reales.
- Prototipado de sistemas de gestion ganadera: al publicarse con licencia "other" y codigo de inferencia incluido, sirve como punto de partida para validar viabilidad tecnica antes de invertir en anotacion real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta evaluacion cualitativa/cuantitativa sobre el conjunto publico Shao UAV cattle: el ensemble cuenta dentro de +-1 vaca en aproximadamente el 72% de los fotogramas de vuelos reales no vistos, y subcuenta rebanos densos (10+ vacas) en aproximadamente 2 vacas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un Faster R-CNN R50-FPN en PyTorch suele requerir del orden de 2-4 GB de VRAM en FP32 para lotes pequenos, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; por el tamano del repo (0,5 GB) y la arquitectura R50-FPN es plausible que quepa en GPU de consumo, pero no hay dato oficial.
- Opciones de despliegue: inferencia via PyTorch/torchvision con los scripts incluidos (predict_coco.py, ens_eval.py). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia de categoria, el modelo pertenece a la familia de detectores Faster R-CNN R50-FPN de torchvision, pero no se dispone de datos de rendimiento de alternativas para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pivonka/countfence-cow-detector | no disponible | no aplica | +-1 vaca en ~72% de fotogramas (Shao UAV) | other | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: existe una brecha sim-to-real documentada por el propio autor.
- En vuelos reales no vistos, el ensemble solo cuenta dentro de +-1 vaca en aproximadamente el 72% de los fotogramas.
- Subcuenta rebanos densos (10+ vacas) en aproximadamente 2 vacas.
- Falla en vacas pequenas y oscuras.
- Genera falsos positivos en vehiculos oscuros, personas con sombras largas y barrancos.
- No es adecuado para conteos exactos de cabezas.
- Licencia "other": no se especifican los terminos exactos de uso comercial; es necesario consultar el repositorio antes de un uso en produccion.
- No se dispone de informacion sobre sesgos, idiomas ni contexto (no aplican a un detector visual).
- El umbral de score (>= 0,8) y el IoU de fusion (0,55) se ajustaron solo sobre conjuntos del simulador, lo que puede no generalizar a dominios reales.
- Riesgo de alucinacion: no aplica como tal, pero si existe riesgo de falsos positivos y falsos negativos en escenas reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pivonka/countfence-cow-detector
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
