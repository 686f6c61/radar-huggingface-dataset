# zhaoshouzhi/Auto-6DPose

## Resumen

Auto-6DPose es un modelo de visión por computador para estimación de pose 6D (posición 3D y orientación) de objetos no vistos previamente, a partir de modelos CAD e instancias segmentadas. Lo desarrollan Shouzhi Zhao, Cong Wang y Haoqiang Fan, en un proyecto conjunto entre Dexmal y la Guanghua School of Management de la Universidad de Pekín.

El modelo resuelve un problema clásico de robótica: localizar y orientar objetos nunca vistos durante el entrenamiento (zero-shot) sin necesidad de reentrenamiento. Un único checkpoint admite inferencia con una sola vista o con múltiples vistas, y funciona tanto con imágenes RGB como en escala de grises o RGB-D, en dos modos de operación (Standard y Fast). Esta flexibilidad modal es su rasgo diferenciador.

Su relevancia actual radica en que cubre estimación de pose zero-shot con modalidades mixtas en un mismo checkpoint, algo poco frecuente en la literatura. El repositorio ocupa 6,8 GB y el checkpoint principal pesa 3,41 GB. La licencia es MIT + NO CLAUDE (MITNC-1.0), con restricciones adicionales asociadas a materiales de DINOv3 de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision para estimacion de pose 6D; el repositorio cita materiales de DINOv3) |
| Parametros totales | no disponible en la model card (checkpoint de 3,41 GB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de vision; no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica / no disponible |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE); materiales DINOv3 sujetos a la DINOv3 License |
| Formato de pesos | PyTorch (model.pt, 3,41 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna, el número de parámetros ni el procedimiento de entrenamiento. Se sabe que es un modelo de visión implementado en PyTorch y que se apoya en materiales de DINOv3 de Meta, cuyos términos de licencia se aplican por separado. El modelo recibe como entrada modelos CAD de los objetos e instancias segmentadas (máscaras) junto con imágenes RGB, en escala de grises o RGB-D, y produce la pose 6D (posición y orientación) de objetos no vistos, en modo zero-shot.

Un mismo checkpoint soporta inferencia con vista única y con múltiples vistas, además de los modos Standard y Fast. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste con refuerzo o preferencias humanas. Tampoco se describe ninguna innovación técnica concreta (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Estimación de pose 6D (posición 3D y orientación) de objetos no vistos, en régimen zero-shot.
- Inferencia con una sola vista y con múltiples vistas usando el mismo checkpoint.
- Soporte de múltiples modalidades de entrada: RGB, escala de grises y RGB-D.
- Dos modos de ejecución: Standard y Fast.
- Uso en el pipeline de robótica de Hugging Face (pipeline: robotics).
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo (modelo de visión puro).

## Casos de uso

- Manipulación robótica de objetos desconocidos: con el modelo CAD del objeto y una máscara de instancia, el modelo estima su pose 6D en una escena real para guiar la pinza; el modo zero-shot evita reentrenar por cada nuevo objeto del almacén.
- Bin picking industrial: usando imágenes RGB-D y múltiples vistas, se obtiene la posición y orientación de piezas apiladas para planificar la extracción, lo que hace útil el soporte RGB-D y multivista del mismo checkpoint.
- Montaje y ensamblaje asistido: el modelo localiza piezas en bruto o semiprocesadas a partir de su CAD, lo que permite al robot verificar la orientación antes de encajar componentes.
- Realidad aumentada y superposición: con una única vista RGB, se estima la pose de objetos para superponer anotaciones o instrucciones sobre la escena; el modo Fast reduce los requisitos de cómputo para aplicaciones interactivas.
- Logística y clasificación de paquetes: el modelo estima la orientación de paquetes para decidir cómo cogerlos o etiquetarlos, usando la modalidad RGB en un entorno de producción sin sensores de profundidad.
- Investigación en visión 3D: sirve como línea base zero-shot para evaluar nuevos benchmarks de estimación de pose 6D con objetos desconocidos y compararlos en modalidades RGB y RGB-D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, el checkpoint pesa 3,41 GB en precisión completa, lo que sugiere un consumo mínimo del orden de esos GB más el overhead de activaciones, pero no hay cifras oficiales.
- GPU recomendadas: no disponibles. No se especifica ningún modelo de GPU.
- No disponible si cabe en GPU de consumo (por ejemplo, RTX 4090) ni en cuáles.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI); el modelo se distribuye como PyTorch (`pytorch`) con archivo `model.pt`.
- Latencia y throughput estimados: no disponibles. El modo Fast indica que existe una configuración orientada a menor coste computacional, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/modalidad | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Auto-6DPose | no disponible (checkpoint 3,41 GB) | Vision; RGB, grises y RGB-D; vista unica y multivista; zero-shot | No publicado | MITNC-1.0 (+ DINOv3 License) | Hugging Face y GitHub |
| Alternativas de estimacion de pose 6D | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se proporcionan datos de otros modelos comparables en la información disponible; la comparación con alternativas queda no disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo.
- Riesgo de alucinación en el sentido de poses erróneas: al operar en zero-shot sobre objetos no vistos, no hay garantía de que las poses estimadas sean correctas si la apariencia difiere mucho del CAD.
- No se indican limitaciones de idioma (no aplica en un modelo de visión) ni de longitud de contexto.
- Restricciones de licencia: MIT con la cláusula "NO CLAUDE"; los materiales de DINOv3 de Meta quedan sujetos a la DINOv3 License, por lo que el uso comercial debe revisar ambas licencias.
- Caveat de producción: la información disponible no incluye benchmarks, requisitos de hardware, ni detalles de arquitectura; conviene evaluar el modelo contra datos propios antes de integrarlo en un sistema crítico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-25, por lo que es muy reciente y cuenta con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zhaoshouzhi/Auto-6DPose
- Checkpoint directo: https://huggingface.co/zhaoshouzhi/Auto-6DPose/resolve/main/model.pt?download=true
- GitHub: https://github.com/ShouzhiZhao/Auto-6DPose
- Detalles del modelo (MODEL.json): https://huggingface.co/zhaoshouzhi/Auto-6DPose/blob/main/MODEL.json
- Licencia: https://huggingface.co/zhaoshouzhi/Auto-6DPose/blob/main/LICENSE
- Licencia DINOv3: https://huggingface.co/zhaoshouzhi/Auto-6DPose/blob/main/LICENSE.md
