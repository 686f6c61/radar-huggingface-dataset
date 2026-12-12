# NorviTech/armiger

## Resumen

Armiger es un clasificador de texto de dominio muy especifico: procesa metadatos de BitTorrent y DHT (nombres de ficheros, tamanos, estructuras de arbol de directorios) para clasificar contenido multimedia. Lo desarrolla NorviTech y se distribuye como un unico fichero ONNX de 8,2 MB en cuantizacion INT8, disenado para inferencia exclusiva en CPU sin GPU ni APIs de pago. La version publica en este repositorio es la variante "standalone" del sistema Armiger Ultra v5.0.0 (familia Foundry Gen-5).

El modelo resuelve un problema concreto de ingenieria: dado un string como un nombre de release torrent, decidir a que categoria de contenido corresponde (audio, video, anime, etc.) con un coste computacional minimo. No es un modelo generativo ni un LLM: es un clasificador supervisado ligero, empaquetado con su vocabulario y calibracion, que corre en entornos de 512 MB de RAM y 1 vCPU.

Su relevancia practica radica en el despliegue: un clasificador de 8 MB que funciona por CPU permite integrar filtrado y etiquetado de metadatos en pipelines de indexacion, clientes torrent o sistemas de moderacion sin infraestructura GPU. La arquitectura interna del clasificador no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de texto; pesos en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 estatico (Static-INT8 calibrado en entrenamiento) |
| Idiomas soportados | en, ja, fr, de, es, it, ru, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`armiger.int8.onnx`, 8.232.221 bytes) |

## Arquitectura y entrenamiento

El repositorio publica un unico fichero ONNX INT8 de 8,2 MB que encapsula el clasificador junto con un `vocab.json` y un `calibration.json` necesarios para la inferencia. La model card menciona que la variante completa Armiger Ultra v5.0.0 emplea un featurizer en Rust sin dependencias, geometria de arbol de ficheros de 40 dimensiones, un indice `mmap` `MIDX0003`, una cascada Static-INT8 calibrada con datos de entrenamiento, un especialista de "hard-slice" en Stage-2.5, un modulo de audio `P(x)` v4.5 y una compuerta de anime AniDB-35K. Esa arquitectura completa suma 30,2 MB de pesos activos en 18 ficheros y se distribuye en un repositorio separado.

La variante standalone de este repositorio no incluye esa cascada completa: es el clasificador ONNX individual con su vocabulario y calibracion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste fino supervisado mas alla del entrenamiento del clasificador. La calibracion INT8 se describe como "train-calibrated", es decir, derivada de datos de entrenamiento en lugar de calibracion post-hoc generica.

## Capacidades

- Clasificacion de texto de metadatos de BitTorrent y DHT: nombres de release, tamanos y rutas de ficheros.
- Etiquetado de categoria de contenido multimedia (audio, video, anime, entre otras).
- Deteccion de tipo de medio a partir de patrones en nombres de fichero.
- Inferencia en CPU pura, sin GPU, con dependencias minimas (NumPy y ONNX Runtime).
- Soporte multilingue declarado para nueve idiomas (en, ja, fr, de, es, it, ru, ko, zh), relevante para nombres de release internacionales.
- Integracion como componente de una cascada mayor (Armiger Ultra) mediante el especialista de hard-slice y la compuerta de anime.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.

## Casos de uso

- Indexacion de trackers y buscadores torrent: clasificar automaticamente cada release por categoria antes de almacenarlo en base de datos, usando el clasificador de 8 MB en el mismo servidor de indexacion sin GPU.
- Filtrado y moderacion de contenido: descartar o etiquetar releases no deseados en un pipeline de ingesta, aprovechando la inferencia CPU de baja latencia.
- Clientes BitTorrent con organizacion automatica: asignar categorias a las descargas entrantes para mover ficheros a carpetas por tipo de medio, con el modelo ejecutandose en el propio cliente.
- Enriquecimiento de metadatos en sistemas DHT: clasificar entradas descubiertas via DHT a gran escala, donde el coste por inferencia en CPU determina la viabilidad economica.
- Preprocesado para sistemas de recomendacion: generar etiquetas de categoria como feature de entrada para un motor de recomendacion de contenido.
- Despliegue en entornos con recursos muy limitados: el modelo cabe en contenedores de 512 MB de RAM y 1 vCPU, lo que permite ejecutarlo en dispositivos edge o instancias de bajo coste.
- Componente de una cascada mayor: usar la variante standalone como primera etapa de clasificacion y derivar los casos dificiles a Armiger Ultra con su especialista de hard-slice.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona metricas operativas de la variante Ultra (paridad `B1`-vs-`B32` de `0.0`, uso de memoria de 119,0 MiB en 4 etapas y 119,4 MiB en 6 etapas dentro de `512m / 1-vCPU`), pero no se aportan cifras de precision, recall o F1 para el clasificador standalone.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU.
- RAM: la variante standalone ocupa 8,2 MB en disco; la variante Ultra completa se ejecuta en 512 MB de RAM con 1 vCPU.
- GPU: no necesaria. No se documenta soporte GPU.
- CPU: cualquier CPU x86 o ARM con ONNX Runtime; el modelo es INT8 y esta pensado para inferencia en CPU.
- Despliegue: ONNX Runtime con el paquete Python `armiger` (`pip install "armiger @ git+https://github.com/spencernorton/armiger.git@v5.0.0"`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de clasificacion de metadatos BitTorrent/DHT con distribucion ONNX INT8.

## Limitaciones y advertencias

- Es un clasificador de dominio especifico: no genera texto ni mantiene conversaciones; usarlo fuera de la clasificacion de metadatos torrent producira resultados sin sentido.
- La arquitectura interna, el tamano en parametros y el contexto maximo no se documentan, lo que dificulta evaluar su comportamiento fuera del dominio previsto.
- El rendimiento real (precision, recall) no esta publicado; conviene validarlo sobre una muestra propia antes de usarlo en produccion.
- Depende de un vocabulario y una calibracion externos (`vocab.json`, `calibration.json`); un desajuste entre ficheros puede degradar la clasificacion.
- Los nombres de release torrent son ruidosos y multilingues; el modelo declara nueve idiomas, pero no se aportan metricas por idioma.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero conviene revisar las condiciones del proyecto Armiger en GitHub por si hay terminos adicionales.
- Riesgo de deriva: los patrones de nomenclatura de releases cambian con el tiempo; un modelo entrenado con un dataset fijo puede perder precision en releases futuros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NorviTech/armiger
- Variante completa Armiger Ultra: https://huggingface.co/NorviTech/armiger-ultra
- Software y configuracion de Armiger: https://github.com/spencernorton/armiger
- Vision general de modelos de NorviTech: https://norvitech.com/ai-models/#armiger
- Grafico de evolucion de sistemas: https://huggingface.co/NorviTech/armiger/resolve/main/assets/chart1_v500_systems_pareto.png
- Grafico de precision y seguridad: https://huggingface.co/NorviTech/armiger/resolve/main/assets/chart2_v500_accuracy_safety_mmgl.png
