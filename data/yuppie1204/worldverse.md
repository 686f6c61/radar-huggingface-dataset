# Yuppie1204/WorldVerse

## Resumen

WorldVerse es un modelo del mundo (world model) de difusion para video que unifica control preciso de camara, organizacion flexible de vistas y sintesis consistente entre vistas. Lo desarrolla Yuppie1204 (equipo liderado por Yuxue Yang) y se publica como un fine-tune del modelo de image-to-video Wan-AI/Wan2.1-I2V-14B-720P. Su tarea principal es image-to-video con control de camara, sintesis de vistas novedosas y generacion multivista.

El modelo resuelve el problema de generar recorridos coherentes por un entorno tridimensional a partir de una o varias imagenes de entrada, manteniendo consistencia geometrica entre vistas y permitiendo controlar la trayectoria de camara. Es relevante porque combina en un unico modelo generacion bidireccional multi-paso ("WorldVerse") y una variante autorregresiva de streaming en 4 pasos ("WorldVerse-AR"), con pesos abiertos bajo licencia Apache 2.0.

Cuenta con 17.241.925.184 parametros (aproximadamente 17,2 mil millones) y se distribuye en la libreria diffusers con pesos en formato safetensors. El repositorio ocupa 83,4 GB y no proporciona datos sobre arquitectura interna, contexto ni idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para video (fine-tune de Wan2.1-I2V-14B-720P); arquitectura interna detallada no disponible |
| Parametros totales | 17.241.925.184 (aproximadamente 17,2 mil millones) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (modelo de difusion para video, no un LLM) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo se identifica como image-to-video, sin especificacion de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

WorldVerse es un modelo de difusion para video obtenido por fine-tuning de Wan-AI/Wan2.1-I2V-14B-720P, un modelo image-to-video de 14B en resolucion 720P. La model card describe dos variantes: WorldVerse, orientada a generacion bidireccional multi-paso, y WorldVerse-AR, orientada a generacion en streaming en 4 pasos. El modelo incorpora etiquetas de world-model, camera-control, novel-view-synthesis y multi-view-generation, lo que indica que el entrenamiento se ha orientado a trayectorias de camara controlables y coherencia entre vistas.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens o frames de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion destacable segun la model card es la unificacion de control de camara preciso, organizacion flexible de vistas y sintesis consistente entre vistas dentro de un mismo marco de difusion, con una variante autorregresiva de bajo numero de pasos para streaming.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) con 17,2B de parametros.
- Control preciso de camara sobre la trayectoria generada.
- Sintesis de vistas novedosas (novel-view-synthesis) coherentes con la entrada.
- Generacion multivista con consistencia entre vistas.
- Generacion bidireccional multi-paso (variante WorldVerse).
- Generacion en streaming en 4 pasos (variante WorldVerse-AR).
- Integracion con la libreria diffusers y pesos en safetensors.
- Soporte de tool calling, agentes, razonamiento de texto, codigo o matematicas: no aplica, es un modelo generativo de video.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Recorridos virtuales por espacios reconstruidos: a partir de una imagen fija, WorldVerse genera un video recorriendo el entorno con una trayectoria de camara controlada, util para visitas virtuales de inmuebles o exposiciones.
- Previsualizacion de escenarios para videojuegos y simulacion: generar clips cortos de vistas novedosas desde una imagen de referencia permite validar el aspecto de un entorno antes de construir el activo en 3D.
- Syntesis de vistas para entrenamiento de modelos 3D: generar multiples vistas coherentes de un objeto o escena sirve como aumento de datos para reconstruccion 3D o reconocimiento.
- Efectos y planificacion de planos en produccion audiovisual: el control de camara permite obtener planos con movimiento especifico sin grabar en localizacion.
- Generacion en streaming para aplicaciones interactivas: la variante WorldVerse-AR de 4 pasos reduce la latencia y facilita su integracion en entornos con respuesta en tiempo casi real.
- Herramientas de creacion de contenido para desarrollo de mundos virtuales: combinar varias imagenes y organizar vistas flexibles ayuda a construir un espacio navegable consistente.
- Investigacion en world models: disponer de pesos abiertos bajo Apache 2.0 permite reproducir y extender trabajos de sintesis multivista y control de camara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; se trata de un modelo de difusion de 17,2B parametros con repositorio de 83,4 GB, lo que sugiere requisitos de VRAM elevados (no confirmados en la informacion).
- GPU recomendadas: no disponibles en la documentacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica uso mediante diffusers y remite al repositorio de GitHub para instrucciones detalladas; otras opciones (vLLM, llama.cpp, Ollama, TGI) no son aplicables o no estan documentadas por ser un modelo de difusion de video.
- Latencia y throughput: no disponibles; la variante WorldVerse-AR se describe como generacion en streaming de 4 pasos, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldVerse | 17,2B | no disponible | no disponible | Apache 2.0 | Hugging Face y ModelScope |
| WorldVerse-AR | no disponible | no disponible | no disponible | no disponible | Hugging Face y ModelScope |
| Wan-AI/Wan2.1-I2V-14B-720P (base) | 14B segun nombre del modelo | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparativo ni de benchmarks publicados en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real no puede verificarse con datos numericos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y artefactos temporales: inherente a los modelos de difusion para video; no se documenta ningun analisis especifico.
- Limitaciones de contexto e idioma: no disponibles; el modelo no es de texto, por lo que la cobertura linguistica no aplica del mismo modo.
- Restricciones de licencia: la licencia es Apache 2.0, permisiva para uso comercial, pero conviene revisar las condiciones heredadas del modelo base Wan2.1-I2V-14B-720P.
- El repositorio pesa 83,4 GB, lo que implica costes de almacenamiento y descarga significativos.
- Es un fine-tune de un modelo base de terceros; la calidad y los sesgos del modelo base pueden heredarse.
- Al no haber documentacion de cuantizaciones oficiales, el despliegue en hardware limitado no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Yuppie1204/WorldVerse
- WorldVerse-AR en Hugging Face: https://huggingface.co/Yuppie1204/WorldVerse-AR
- Paper arXiv: https://arxiv.org/abs/2612.39578
- Sitio del proyecto: https://world-verse.github.io/
- GitHub: https://github.com/YuxueYang1204/WorldVerse
- ModelScope: https://www.modelscope.cn/models/Yuppie1204/WorldVerse
- ModelScope (WorldVerse-AR): https://modelscope.cn/models/Yuppie1204/WorldVerse-AR
- Video demo en Bilibili: https://www.bilibili.com/video/BV1puUXzoEcJ
- Video demo en YouTube: https://youtu.be/TS6JEPuj6jw
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-720P
