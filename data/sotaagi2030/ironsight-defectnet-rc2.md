# SOTAagi2030/Ironsight-DefectNet-RC2

## Resumen

Ironsight DefectNet RC2 es un modelo de clasificación de imágenes basado en un backbone de visión compacto de la librería `timm`, afinado específicamente para la detección de defectos superficiales en entornos de inspección industrial. Lo desarrolla el autor SOTAagi2030 y se distribuye como un checkpoint "release candidate" seleccionado de un barrido de entrenamiento del tercer trimestre, empaquetado junto con su configuración de preprocesado y sin estado de entrenamiento.

El modelo resuelve un problema acotado pero crítico en fabricación: la clasificación automática de defectos en cuatro líneas de producción concretas (defectos de fundición, cordones de soldadura, uniones soldadas de PCB y tejido textil). No es un modelo de propósito general, sino un clasificador especializado con un perfil de despliegue definido: entradas de 640x640 píxeles RGB, latencia por lote de 30,5 ms y un artefacto de 148,2 MB.

Su relevancia reside en que ofrece una precisión macro media del 0,922 en los conjuntos de test retenidos, con licencia Apache 2.0, lo que facilita su integración en pipelines de control de calidad. Es un modelo pequeño y desplegable en hardware modesto, pensado para cribado offline más que para decisiones críticas de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de visión `ironsight_vit` (timm), transformer de visión |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del artefacto | 148,2 MB |
| Entrada esperada | 640x640 RGB, normalizada según `preprocessor_config.json` |
| Latencia por lote | 30,5 ms |
| Run de origen | run_07 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de visión identificado en los tags como `ironsight_vit`, integrado en la librería `timm` como clasificador de imágenes. El checkpoint corresponde a la release candidate 2, seleccionada de un barrido de entrenamiento del tercer trimestre (run_07). Se ha afinado sobre cuatro líneas de inspección de producción, lo que sugiere un ajuste supervisado con datos etiquetados de cada línea.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de aumento de datos, regularización o ajuste fino con refuerzo. El modelo se publica sin estado de entrenamiento, solo con los pesos y la configuración de preprocesado. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de imágenes de defectos superficiales en cuatro dominios: defectos de fundición, cordones de soldadura, uniones soldadas de PCB y tejido textil.
- Precisión Top-1 documentada por línea: 0,941 (fundición), 0,922 (soldadura), 0,905 (PCB) y 0,919 (tejido).
- Procesamiento de recortes de imagen de 640x640 píxeles en RGB con normalización definida en `preprocessor_config.json`.
- Inferencia por lotes con latencia de 30,5 ms por lote.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un clasificador de imágenes, no un modelo generativo).
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión generativa ni audio.

## Casos de uso

- **Cribado de calidad en línea de fundición**: el modelo clasifica recortes de piezas fundidas y detecta defectos superficiales con una precisión Top-1 de 0,941, adecuado para un primer filtro antes de la inspección humana.
- **Inspección de cordones de soldadura**: con 0,922 de precisión, se integra en una estación de verificación para marcar soldaduras sospechosas y reducir el volumen de revisión manual.
- **Control de uniones soldadas en PCB**: clasifica juntas de soldadura con 0,905 de precisión, útil en líneas de ensamblaje electrónico para detectar defectos antes del test funcional.
- **Verificación de tejido textil**: detecta defectos en el tejido con 0,919 de precisión, aplicable en control de calidad de producción textil.
- **Cribado offline por lotes**: dado su perfil de latencia (30,5 ms por lote) y tamaño (148,2 MB), puede ejecutarse en servidores modestos para revisar lotes de imágenes ya capturadas.
- **Pre-filtrado en pipelines de visión industrial**: al ser un modelo compacto con licencia Apache 2.0, se puede incrustar en un pipeline de inspección existente como etapa de clasificación previa a modelos más costosos.
- **Prototipado de sistemas de inspección**: sirve como base para validar un flujo de captura, preprocesado y clasificación antes de invertir en un modelo a medida.

## Benchmarks y rendimiento

Resultados de precisión Top-1 en el split de test retenido de cada línea de inspección, según la model card:

| Linea de inspeccion | Top-1 accuracy |
|---|---|
| Defectos de fundicion (casting) | 0,941 |
| Cordones de soldadura (weld seams) | 0,922 |
| Uniones soldadas de PCB (PCB solder joints) | 0,905 |
| Tejido textil (fabric weave) | 0,919 |
| **Media macro** | **0,922** |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un clasificador de imágenes especializado.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; con un artefacto de 148,2 MB en safetensors, la huella en memoria es reducida y cabe holgadamente en GPUs de consumo.
- **GPU recomendadas**: no especificadas por el autor; por tamaño, es viable en GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como en A100/H100 para despliegues de alto volumen.
- **Cabe en GPU de consumo**: sí, dado el tamaño del artefacto (148,2 MB) y la naturaleza de clasificador de imágenes.
- **Opciones de despliegue**: al estar basado en `timm`, puede servirse con PyTorch/TorchScript, ONNX Runtime, o frameworks de serving como TorchServe o Triton. No se documentan integraciones con vLLM, llama.cpp u Ollama (no aplicables a un clasificador de imágenes).
- **Latencia y throughput**: latencia por lote de 30,5 ms según el perfil de despliegue del autor; el throughput exacto depende del hardware y del tamaño de lote.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un checkpoint especializado en cuatro líneas de inspección concretas, sin datos de comparación con otros clasificadores de defectos industriales. No disponible.

## Limitaciones y advertencias

- **Sesgos conocidos**: no documentados por el autor; al entrenarse en cuatro líneas de producción específicas, puede presentar sesgo hacia las condiciones de captura de esas líneas.
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación.
- **Limitaciones de contexto o idioma**: el modelo no procesa lenguaje; su alcance se limita a las cuatro líneas de inspección evaluadas.
- **Generalización limitada**: no fue evaluado en líneas fuera de los cuatro splits listados y puede degradarse bajo condiciones de iluminación que difieran materialmente de la configuración de captura del entrenamiento.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el autor advierte que no está certificado para decisiones de aceptación/rechazo en entornos críticos de seguridad.
- **Caveat para producción**: es un release candidate (RC2); conviene validar su comportamiento en la línea concreta antes de desplegarlo y monitorizar la deriva de datos.

## Enlaces

- Hugging Face: https://huggingface.co/SOTAagi2030/Ironsight-DefectNet-RC2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
