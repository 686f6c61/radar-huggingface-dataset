# SugaryCoffee/BedNet

## Resumen

BedNet es un clasificador binario de imagenes desarrollado por SugaryCoffee para responder a una unica pregunta desde una camara fija de cama de impresora 3D: hay o no un objeto impreso sobre la superficie de impresion. El modelo se construye sobre una EfficientNet-B0 preentrenada en ImageNet, con la cabeza final reemplazada por una salida de dos clases (cama libre frente a cama ocupada), y se distribuye como checkpoint PyTorch y como grafo ONNX listo para inferencia en produccion.

El modelo esta pensado para granjas de impresion 3D autonomizadas, donde se necesita liberar piezas terminadas sin que un operario revise cada fotograma de cada camara. Con unos 4,0 millones de parametros y un fichero de 16 MB en fp32, BedNet prioriza latencia y huella minima (en torno a 30 ms por fotograma en CPU y menos de 5 ms en GPU) sobre precision absoluta. La version v2, publicada el 26 de septiembre de 2026, alcanza un 95,0 % de exactitud y 0,978 de AUC sobre etiquetas validadas por operario tras corregir los fallos de la v1.

La relevancia actual del modelo no reside en su tamano ni en su arquitectura, sino en el caso de uso concreto y en la honestidad de su documentacion: la model card describe un fallo de produccion real de la v1 (15 de 15 fotogramas retenidos clasificados erroneamente como vacios), la correccion del conjunto de etiquetas y el despliegue de la v2 en modo sombra antes de habilitarla para liberaciones reales. Es un ejemplo de modelo de vision pequeno, especializado y con calibracion de umbrales orientada a seguridad operativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (backbone preentrenado en ImageNet, ajuste fino completo) |
| Parametros totales | 4.010.110 (~4,0 M); la cabeza de 2 clases aporta 2.562 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 288x288) |
| Tipos de cuantizacion | no disponible (se distribuye fp32; exportacion ONNX en opset 17) |
| Idiomas soportados | no aplica (clasificacion de imagenes, sin modulo de lenguaje) |
| Licencia | CC-BY 4.0 (atribucion obligatoria) |
| Formato de pesos | PyTorch (`bednet.pt`) y ONNX (`bednet.onnx`) |
| Entrada | imagen RGB redimensionada bilinealmente a 288x288, normalizacion ImageNet |
| Salida | logits `[clear, occupied]`, softmax, P(occupied) |
| Tamano del fichero | 16 MB en fp32 |
| Velocidad | ~30 ms/fotograma en CPU (onnxruntime-node), <5 ms/fotograma en GPU |

## Arquitectura y entrenamiento

BedNet parte de EfficientNet-B0 preentrenada en ImageNet y sustituye la capa de clasificacion por una cabeza lineal de dos salidas (cama libre, cama ocupada). El ajuste fino es completo, no solo de la cabeza, aunque la model card reconoce que con el volumen de datos disponible la diferencia frente a una sonda lineal sobre el backbone congelado es marginal: 0,891 de exactitud con ajuste fino frente a 0,896 de la sonda congelada, y 0,960 frente a 0,957 de AUC. El valor real del ajuste fino, segun el autor, esta en la calibracion de probabilidades, que permite fijar un umbral de liberacion automatica con cero falsos positivos, y en la localizacion Grad-CAM.

El entrenamiento se realizo con aproximadamente 1.200 fotogramas procedentes de 29 impresoras de una granja, con etiquetas derivadas de eventos operativos y auditadas manualmente por el operario (7 correcciones aplicadas). La particion es consciente de grupo: todos los fotogramas de una misma camara van a un unico split, de modo que el conjunto de test contiene exclusivamente dispositivos no vistos durante el entrenamiento. La convencion de etiquetado es estricta: cama libre significa cama limpia, y restos de filamento o suciedad cuentan como ocupado. La v2 se reentreno sobre un conjunto de 1.234 etiquetas validadas por operario tras detectarse el fallo de la v1 con piezas oscuras y pequenas sobre camas texturizadas oscuras.

## Capacidades

- Clasificacion binaria de imagen: distingue cama de impresora vacia frente a cama con pieza impresa.
- Inferencia de baja latencia: aproximadamente 30 ms por fotograma en CPU y menos de 5 ms en GPU, adecuada para procesar en tiempo real multiples camaras.
- Exportacion ONNX (opset 17) para despliegue embebido mediante onnxruntime-node en el propio proceso de la aplicacion.
- Calibracion de probabilidades orientada a umbral: con P(occupied) menor o igual a 0,15 se obtuvieron cero liberaciones falsas sobre el conjunto de test retenido.
- Localizacion Grad-CAM para inspeccion visual de las regiones que sustentan la decision.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un clasificador de vision.
- No dispone de modo de razonamiento ni de etiquetas think; no hay modulo generativo.

## Casos de uso

- Liberacion automatica de piezas en granjas de impresion 3D: el modelo actua como via rapida que solo autoriza la liberacion cuando la prediccion de cama libre es suficientemente confiada (P(occupied) menor o igual a 0,15), delegando el resto a un revisor humano o a un juez LLM. Es su proposito principal y el escenario para el que fue entrenado.
- Monitorizacion multi-camara en tiempo real: con menos de 5 ms por fotograma en GPU, una sola GPU puede procesar las senales de decenas de impresoras, lo que permite cubrir una granja entera sin infraestructura dedicada por maquina.
- Despliegue en el borde (edge): el fichero ONNX de 16 MB y los 30 ms por fotograma en CPU permiten ejecutar el modelo en el propio servidor de la impresora o en un mini PC, sin depender de la nube ni de GPU.
- Filtro previo en pipelines de control de calidad: descarta fotogramas claramente vacios antes de enviar el resto a un modelo mayor o a un operario, reduciendo el coste de revision manual.
- Deteccion de fallos de retirada de piezas: si tras un ciclo de liberacion la camara sigue detectando cama ocupada, el sistema puede marcar la incidencia, ya que la convencion de etiquetado considera ocupado cualquier resto en la superficie.
- Validacion en modo sombra de nuevos despliegues: el modelo puede ejecutarse en paralelo a los controles existentes para comparar sus decisiones con las de un juez LLM antes de habilitar liberaciones reales, tal como se hizo con la v2.
- Prototipado rapido de clasificadores de vision especializados: sirve como plantilla de ajuste fino de EfficientNet-B0 con particion consciente de grupo y exportacion ONNX para dominios de camara fija.

## Benchmarks y rendimiento

Resultados sobre el split de test retenido (201 fotogramas de impresoras no vistas) frente a etiquetas validadas por operario:

| Metrica | Valor |
|---|---|
| Exactitud global | 0,891 |
| Precision clase ocupado | 0,893 |
| Recall clase ocupado | 0,909 |
| Precision clase libre | 0,888 |
| Recall clase libre | 0,868 |
| AUC | 0,960 |

Comparativa antes y despues del ajuste fino sobre el mismo conjunto de test:

| Configuracion | Exactitud | AUC |
|---|---|---|
| Azar | 0,500 | 0,500 |
| Backbone ImageNet congelado + sonda lineal | 0,896 | 0,957 |
| BedNet (ajuste fino completo) | 0,891 | 0,960 |

Resultados de la version v2 (reentrenada con 1.234 etiquetas corregidas):

| Metrica | Valor |
|---|---|
| Exactitud en test | 95,0 % |
| AUC | 0,978 |
| Eventos DANGER en modo sombra | 0 sobre 28 comprobaciones |
| Liberaciones coincidentes con el juez LLM | 6 |
| Omisiones conservadoras | 5 (solo coste de velocidad) |

Calibracion de umbral en produccion: cero liberaciones falsas sobre el conjunto retenido con umbral P(occupied) menor o igual a 0,15; el primer falso positivo aparece en el umbral 0,20.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para el modelo (16 MB de pesos) mas el buffer de activaciones de una EfficientNet-B0 a 288x288; cualquier GPU con 2 GB o mas es suficiente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para alto throughput, una RTX 4090, A100 o H100 permiten procesar muchas camaras en paralelo con latencias por debajo de 5 ms por fotograma.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050 o superiores, e incluso en aceleradores integrados.
- Despliegue: ONNX Runtime (probado con onnxruntime-node), PyTorch nativo; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision.
- Latencia y throughput: aproximadamente 30 ms por fotograma en CPU y menos de 5 ms por fotograma en GPU; el throughput exacto en imagenes por segundo no esta disponible.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos en la informacion disponible. Como referencia arquitectonica, la familia EfficientNet-B0 (5,3 M de parametros en su version original de 1.000 clases) es el punto de partida del modelo, pero no se dispone de datos de otros clasificadores de ocupacion de cama de impresora 3D con los que contrastar.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BedNet | ~4,0 M | no aplica | Clasificacion binaria de cama de impresora 3D | CC-BY 4.0 | Hugging Face, ONNX y PyTorch |
| EfficientNet-B0 (ImageNet) | ~5,3 M | no aplica | Clasificacion de 1.000 clases genericas | Apache 2.0 (referencia) | Ampliamente disponible |
| Alternativas especificas de dominio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio estrictamente limitado: disenado para camaras fijas de cama en impresoras FDM con superficies PEI o acero laminado y luz de taller mixta; no es fiable con fotografias arbitrarias de impresiones 3D ni con otras perspectivas.
- Volumen de datos muy reducido: aproximadamente 1.200 fotogramas de una sola granja; el propio autor senala que mas datos etiquetados, no mas tecnicas de entrenamiento, es lo que mejoraria la metrica.
- Historial de fallo grave en produccion: la v1 se retiro el 25 de septiembre de 2026 tras clasificar como vacias 15 de 15 imagenes retenidas que contenian piezas impresas (piezas oscuras y pequenas sobre camas oscuras texturizadas). La v2 corrige el problema, pero el caso ilustra la fragilidad del enfoque de imagen unica.
- Riesgo de falsos negativos en condiciones visuales adversas: piezas de bajo contraste, iluminacion deficiente o camas texturizadas oscuras siguen siendo el punto debil; el autor propone como siguiente generacion un modelo de par de codificadores que compare imagen de referencia e imagen actual.
- Convencion de etiquetado estricta: restos de filamento o suciedad cuentan como cama ocupada, lo que puede generar bloqueos en entornos con superficies no perfectamente limpias.
- Uso previsto como acelerador, no como autoridad: el modelo nunca debe anular otras comprobaciones de seguridad; solo debe autorizar liberaciones con predicciones muy confiadas.
- Licencia CC-BY 4.0: permite uso comercial con atribucion obligatoria; no se especifican restricciones adicionales, pero conviene revisar los terminos exactos antes de integrarlo en un producto.
- Sin capacidades de lenguaje, razonamiento ni agentes: cualquier decision compleja debe delegarse a otro componente del sistema.

## Enlaces

- Hugging Face: https://huggingface.co/SugaryCoffee/BedNet
- Repositorio GitHub: https://github.com/SugaryCoffee00/BedNet
