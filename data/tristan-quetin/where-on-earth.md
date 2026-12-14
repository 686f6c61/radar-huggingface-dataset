# tristan-quetin/where-on-earth

## Resumen

Where-on-earth es un conjunto de cuatro modelos de geolocalizacion visual desarrollados por tristan-quetin que, dada una fotografia, generan una distribucion de probabilidad sobre la ubicacion geografica de la que podria proceder. El sistema combina un codificador de imagen (PE-Core-G o DINOv3-L) con una sonda de flow matching, inspirada en PLONK, que muestrea coordenadas de latitud y longitud a partir de los tokens de parche del codificador.

Los cuatro modelos se organizan en dos ejes: el codificador de imagen empleado (PE-Core-G con adaptadores LoRA, o DINOv3-L congelado) y el conjunto de datos de entrenamiento (MP-16, fotografias generalistas de Flickr, u OpenStreetView-5M, vistas de calle). El repositorio contiene unicamente los pesos de la cabeza de prediccion y, en el caso de PE-Core-G, los adaptadores LoRA; los codificadores deben descargarse por separado desde sus repositorios originales.

El modelo es relevante para investigacion en geolocalizacion visual y razonamiento geoespacial, ya que produce una distribucion completa de ubicaciones candidatas en lugar de una unica prediccion puntual, lo que permite cuantificar la incertidumbre. Se distribuye bajo licencia MIT, con la salvedad de que el codificador DINOv3-L esta sujeto a la licencia propia de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagen ViT (PE-Core-G o DINOv3-L) + sonda de flow matching sobre tokens de parche |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen; patch de 14 px en PE-Core-G a 448 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | MIT (pesos); PE-Core-G bajo Apache 2.0; DINOv3-L bajo DINOv3 License de Meta |
| Formato de pesos | safetensors (con config.json por variante) |

## Arquitectura y entrenamiento

Cada variante empareja un codificador de imagen con una sonda de flow matching. El codificador procesa la fotografia y extrae tokens de parche; la sonda aprende un campo de velocidad que transforma una distribucion base en una distribucion de coordenadas (latitud, longitud) sobre la Tierra, siguiendo el enfoque de PLONK. El muestreo se realiza con un integrador de flow matching (en el ejemplo de la model card, 1.024 muestras en 20 pasos, sin guidance).

Las cuatro variantes se diferencian en el codificador y en los datos de entrenamiento: PE-Core-G (timm/vit_pe_core_gigantic_patch14_448.fb) afinado con LoRA, y DINOv3-L (facebook/dinov3-vitl16-pretrain-lvd1689m) mantenido congelado. Cada codificador se entrena con dos conjuntos: MP-16 (fotografias generalistas de Flickr) y OpenStreetView-5M (vistas de calle). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Geolocalizacion visual: estima una distribucion de coordenadas (latitud, longitud) a partir de una imagen.
- Muestreo probabilistico: genera multiples muestras de ubicacion y permite calcular densidad y distancia entre candidatos (funcion `best_guess`).
- Cuantificacion de incertidumbre: la dispersion de las muestras refleja la confianza del modelo (muestras dispersas ante fotos con pocas pistas).
- Dos dominios de entrenamiento: fotografias generalistas (MP-16) y vistas de calle (OpenStreetView-5M).
- Dos codificadores intercambiables: PE-Core-G con LoRA y DINOv3-L congelado.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues; es un modelo puramente de vision y prediccion geoespacial.

## Casos de uso

- Investigacion en geolocalizacion visual: el modelo permite estudiar hasta que punto un codificador de imagen captura informacion geografica, comparando PE-Core-G frente a DINOv3-L y MP-16 frente a OpenStreetView-5M en un mismo marco experimental.
- Analisis de imagenes de archivo o prensa: dada una fotografia sin metadatos EXIF, el modelo genera un conjunto de ubicaciones candidatas que un analista puede revisar y contrastar con otras fuentes.
- Estimacion de incertidumbre en predicciones geoespaciales: al devolver una distribucion de muestras, permite distinguir casos de alta confianza (cluster compacto) de casos ambiguos (muestras dispersas), algo util en pipelines que necesitan umbrales de confianza.
- Verificacion de coherencia geografica en datasets: comprobar si las coordenadas declaradas de imagenes de un conjunto de datos son compatibles con la distribucion predicha por el modelo.
- Sistemas de apoyo a la catalogacion de fotografias: sugerir ubicaciones candidatas para imagenes sin geotag en flujos de trabajo de archivo o documentacion.
- Evaluacion comparativa de codificadores visuales: usar la sonda de flow matching como banco de pruebas para medir la calidad de las representaciones de PE-Core-G y DINOv3-L en una tarea concreta de razonamiento espacial.
- Demostraciones interactivas: integrar el modelo en una Space de Hugging Face (el autor publica una demo) para explorar predicciones sobre imagenes de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 1,0 GB e incluye solo la cabeza y los adaptadores LoRA; a ello hay que sumar la memoria del codificador de imagen (PE-Core-G o DINOv3-L), no cuantificada en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de los codificadores ViT de gran escala, se requiere una GPU con memoria suficiente para cargar el codificador y ejecutar el muestreo; el autor no especifica modelos concretos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el codigo de la demo del autor (paquete `geolocator`, con clases `Geolocator` y `best_guess`) sobre Python y PIL; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El ejemplo de la model card ejecuta 1.024 muestras en 20 pasos de flow matching, sin tiempos reportados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Where-on-earth (este) | ViT + sonda flow matching para geolocalizacion | no disponible | no disponible | MIT (pesos); PE-Core-G Apache 2.0; DINOv3-L DINOv3 License | Hugging Face (tristan-quetin/where-on-earth) |
| PLONK | Sonda de flow matching sobre codificador visual (referencia metodologica) | no disponible | no disponible | no disponible | Proyecto de investigacion (nicolas-dufour.github.io/plonk) |
| Modelos de geolocalizacion basados en clasificacion de paises/regiones | Clasificadores de imagen | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Las muestras son conjeturas: una foto con pocas pistas produce muestras dispersas, y un cluster compacto puede aun asi ser incorrecto.
- El modelo esta destinado a investigacion en geolocalizacion visual; el autor pide explicitamente no usarlo para localizar a personas, en aplicaciones militares ni para causar dano.
- Riesgo de alucinacion geografica: el modelo puede generar ubicaciones plausibles pero erroneas, especialmente en imagenes sin referencias visuales distintivas.
- La licencia MIT de los pesos no cubre los codificadores: PE-Core-G esta bajo Apache 2.0 y DINOv3-L bajo la DINOv3 License de Meta, con condiciones propias que deben revisarse antes de uso comercial.
- Los codificadores no estan incluidos en el repositorio y deben obtenerse por separado, lo que anade dependencias externas y requisitos de licencia.
- No se dispone de informacion sobre sesgos geograficos, cobertura por regiones ni rendimiento en idiomas o dominios no representados en MP-16 u OpenStreetView-5M.
- No hay datos publicados de benchmarks, latencia ni requisitos de hardware, lo que dificulta evaluar su idoneidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tristan-quetin/where-on-earth
- Demo (Space): https://huggingface.co/spaces/tristan-quetin/where-on-earth
- PLONK (referencia metodologica): https://nicolas-dufour.github.io/plonk
- Codificador PE-Core-G: timm/vit_pe_core_gigantic_patch14_448.fb
- Codificador DINOv3-L: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
- Dataset OpenStreetView-5M: osv5m/osv5m
