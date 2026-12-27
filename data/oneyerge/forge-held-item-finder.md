# oneyerge/forge-held-item-finder

## Resumen

Forge Held Item Finder es una herramienta de segmentación de mallas 3D publicada por el usuario oneyerge dentro del proyecto Text2Model Forge. Su función concreta es localizar en un personaje 3D generado como una única malla los objetos que sostiene (espada, escudo, cetro, etc.), de modo que el pipeline de rigging pueda mantener dichos objetos rígidos en lugar de deformarlos junto con el brazo durante la animación. No se trata de un modelo entrenado desde cero, sino de un orquestador que combina dos modelos existentes: Qwen3-VL 8B (detección y descripción de objetos en renders) y SAM 2.1 large (segmentación a partir de cajas).

El problema que resuelve es habitual en pipelines de image-to-3D: los generadores devuelven personaje y arma fusionados en una sola superficie, y los métodos basados en distancia a los huesos fallan (cortan una espada en dos o detectan solo medio escudo). La propuesta renderiza el personaje desde ocho ángulos, pide a Qwen3-VL que liste lo que sostiene y dibuje cajas, convierte esas cajas en máscaras con SAM 2.1 y las proyecta de vuelta a los vértices de la malla, con una verificación adicional desde doce ángulos. Es relevante ahora porque demuestra un patrón práctico de composición de modelos visión-lenguaje y segmentación para resolver tareas de geometría 3D sin entrenamiento adicional.

El repositorio en Hugging Face no contiene pesos propios (tamaño 0.0 GB); la herramienta se distribuye como código Python en GitHub y depende de Ollama y de los pesos de SAM 2.1 large descargados aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Herramienta de orquestación multimodal (pipeline de render multiángulo + VLM Qwen3-VL 8B sobre Ollama + SAM 2.1 large para segmentación); no es una red neuronal propia |
| Parametros totales | No disponible como modelo único; depende de Qwen3-VL 8B (8B) y SAM 2.1 large (tamaño exacto no especificado en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para la herramienta; Qwen3-VL 8B distribuido vía Ollama con cuantización por defecto del proveedor (no especificada) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (el repo no incluye pesos); entradas/salidas: malla GLB, salida en NPZ (etiquetas por vértice) y JSON (veredictos) |

## Arquitectura y entrenamiento

La herramienta no entrena ningún componente. El pipeline funciona así: se renderiza el personaje desde ocho ángulos; Qwen3-VL 8B (servido mediante Ollama con el tag `qwen3-vl:8b-instruct`) enumera los objetos sostenidos y dibuja una caja delimitadora para cada uno; SAM 2.1 large convierte cada caja en una máscara de imagen; las máscaras se proyectan de vuelta a la malla para asignar una etiqueta a cada vértice (0 = cuerpo, 1 = primer objeto, etc.); finalmente se verifica el resultado desde doce ángulos adicionales. El sistema puede aceptar nombres de objeto explícitos mediante el argumento `--items` (por ejemplo `longsword "round shield"`) o descubrirlos automáticamente.

La innovación principal es el propio diseño de composición: sustituye una heurística geométrica (distancia a los huesos) por un bucle de percepción visión-lenguaje más segmentación y verificación multiángulo, con la opción de nombrar los objetos cuando se conocen. Según el autor, la versión inicial solo buscaba los objetos descritos en el texto de generación y pasó 11 de 12 personajes de prueba; el caso fallido contenía un cetro no descrito, lo que motivó añadir el paso de listado de objetos. Con ese cambio, 22 de 22 personajes pasaron la prueba (criterio: al menos 90 % del objeto marcado y como máximo 3 % del cuerpo incluido), incluyendo siete con arma y escudo y uno sin objetos.

## Capacidades

- Segmentación de mallas 3D: identifica qué vértices pertenecen a objetos sostenidos por un personaje generado como malla única.
- Descubrimiento automático de objetos sostenidos a partir de renders multiángulo, mediante el VLM Qwen3-VL 8B.
- Aceptación de nombres de objeto explícitos para guiar la búsqueda.
- Clasificación de cada objeto con tres veredictos: encontrado, no seguro o nada sostenido; solo se marcan los encontrados.
- Verificación multiángulo (12 vistas adicionales) para descartar falsos positivos.
- Salida exportable: etiquetas por vértice en NPZ y veredictos en JSON, consumibles por el pipeline de rigging de Text2Model Forge.
- Integración con el pipeline completo de animación: el autor informa de un caballero cuyo espadón y escudo permanecieron en una pieza tras la animación de ataque.
- Requiere Python 3.12 o superior, Ollama y los pesos de SAM 2.1 large.

## Casos de uso

- **Rigging de personajes con arma**: el pipeline de Text2Model Forge usa las etiquetas por vértice para asignar los objetos sostenidos a un hueso rígido (por ejemplo, la mano o el arma) en lugar de mezclarlos con el deformado del brazo, evitando que una espada se doble durante una animación.
- **Animación de personajes generados por image-to-3D**: cuando el generador devuelve personaje y escudo como una sola superficie, la herramienta aísla el escudo y permite animar el brazo sin deformar el objeto, como demuestra el caso del caballero con espadón y escudo redondo.
- **Preprocesado automatizado de assets**: integrado en un script de CI o de generación de assets, procesa lotes de GLB y deja los NPZ/JSON listos para el rigger sin intervención manual.
- **Control manual cuando se conoce el contenido**: si el pipeline de generación conoce el arma (por ejemplo, por el prompt de texto), se pasa con `--items` para reducir la ambigüedad del descubrimiento automático.
- **Detección de personajes sin objetos**: el veredicto "nada sostenido" (validado en el personaje de manos vacías de la prueba) permite filtrar personajes que no requieren paso de rigging de objetos.
- **Investigación en percepción 3D**: sirve como referencia reproducible de un pipeline VLM + SAM que proyecta máscaras 2D a vértices 3D, útil para experimentar con cambios en número de vistas, umbrales o modelos base.
- **Validación de calidad de mallas generadas**: los veredictos "no seguro" pueden emplearse para marcar assets que requieren revisión manual antes de entrar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una evaluación interna: 11 de 12 personajes superados en la versión inicial (buscando solo objetos descritos), y 22 de 22 con la versión final (12 personajes nuevos y 10 anteriores), bajo el criterio de al menos 90 % del objeto marcado y como máximo 3 % del cuerpo incluido.

## Requisitos de hardware

- **VRAM estimada**: no especificada por el autor. Por los componentes implicados, se requiere memoria suficiente para Qwen3-VL 8B en Ollama (del orden de 5-8 GB en cuantizaciones de 4 a 8 bits, no confirmado en la información) más SAM 2.1 large en GPU.
- **Rendimiento reportado**: aproximadamente un minuto por personaje en una RTX 5090, según el autor.
- **GPU recomendadas**: el autor solo cita la RTX 5090 como referencia de pruebas; no hay datos sobre otras GPU.
- **Consumer GPU**: el pipeline se ejecutó en una RTX 5090 (consumer de gama alta); no hay información sobre GPUs de gama inferior.
- **Despliegue**: el componente VLM se sirve con Ollama (`ollama pull qwen3-vl:8b-instruct`); SAM 2.1 large se usa desde una carpeta de pesos local pasada con `--weights`; el script es `resources/adapters/held_item_finder.py` del repositorio de GitHub, instalado con `pip install -e ".[motion]"`.
- **Latencia y throughput**: alrededor de 60 segundos por personaje en RTX 5090; sin datos de throughput en lote.

## Comparativa con modelos similares

| Tool | Enfoque | Entrenamiento propio | Requisitos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forge Held Item Finder | Render multiángulo + Qwen3-VL 8B + SAM 2.1 large + proyección a vértices | No | Python 3.12+, Ollama, SAM 2.1 large, GPU (RTX 5090 probada) | Apache 2.0 | Código en GitHub; repositorio de HF sin pesos |
| Heurística de distancia a huesos (método anterior del propio autor) | Regla geométrica sobre el esqueleto | No | Solo el pipeline de rigging | No disponible | No disponible como paquete independiente |
| SAM 2.1 large | Segmentación 2D a partir de cajas o puntos | Sí (modelo base) | GPU; pesos separados | No especificada en la información | Hugging Face (facebook/sam2.1-hiera-large) |
| Qwen3-VL 8B | VLM para detección y descripción de objetos en renders | Sí (modelo base) | Ollama o similar | No especificada en la información | Ollama y Hugging Face |

No hay información sobre otras herramientas equivalentes de segmentación de objetos sostenidos en mallas 3D generadas por IA.

## Limitaciones y advertencias

- **Nombres imprecisos**: el VLM puede reportar una daga como espada o una maza como hacha; según el autor, la parte marcada sigue siendo correcta.
- **Dominio de prueba limitado**: se evaluó con personajes generados desde texto, en posición erguida y con uno o dos objetos; no hay datos para poses dinámicas, criaturas, personajes sentados ni mallas con muchos objetos.
- **Vértices de los dedos**: los vértices de los dedos que rodean el mango a veces se marcan como parte del objeto.
- **Dependencia de dos modelos externos**: la precisión final está acotada por Qwen3-VL 8B y SAM 2.1 large; no se reporta evaluación de sensibilidad a sus versiones o cuantizaciones.
- **Sin pesos en Hugging Face**: el repositorio de HF tiene 0.0 GB; hay que clonar el código de GitHub y descargar SAM 2.1 large por separado, con las licencias correspondientes.
- **Licencia**: la herramienta es Apache 2.0, pero las licencias de Qwen3-VL 8B y SAM 2.1 large no aparecen en la información proporcionada y deben verificarse antes de uso comercial.
- **Metodología de evaluación interna**: la prueba de 22 personajes es pequeña y definida por el propio autor; no hay benchmarks públicos ni comparación con métodos alternativos.
- **Idioma**: la documentación y los prompts están en inglés; no se indica soporte para otros idiomas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oneyerge/forge-held-item-finder
- Código fuente: https://github.com/oney-erge/text2model-forge
- Vídeo demostrativo: https://youtu.be/aS49RtcflrE
- Pesos de SAM 2.1 large: https://huggingface.co/facebook/sam2.1-hiera-large
- Ollama: https://ollama.com
