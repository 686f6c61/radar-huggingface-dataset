# ZauuuiD/SitrLens

## Resumen

SitrLens es un clasificador de imagenes de alimentos desarrollado por ZauuuiD, enfocado en platos consumidos en Arabia Saudi (incluye cocina saudí, del Golfo, yemeni, levantina, jordana, egipcia, india, asiatica, dulces y bebidas). Se construye como una cabeza lineal entrenada sobre caracteristicas congeladas de `google/siglip2-base-patch16-224`, e incluye 129 categorias de alimentos. El modelo esta publicado en Hugging Face con licencia Apache 2.0 y pipeline `image-classification`.

La relevancia del modelo radica en su especializacion: mientras que la mayoria de reconocedores de alimentos genericos se centran en cocina occidental, SitrLens cubre platos regionales arabes de forma especifica. El modelo se distribuye como un head en NumPy (`model.npz`, sin pickle), acompanado de codigo, tabla de alimentos y guia de uso en un repositorio de GitHub.

El modelo reporta un 78% de Top-1 y 89% de Top-3 en fotos similares, y un 75% de Top-1 con 87% de Top-3 en fuentes no vistas. Estas metricas cubren unicamente los 75 alimentos con fotos de entrenamiento; los otros 54 se reconocen a partir de descripciones textuales y no estan medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2 (base-patch16-224) con cabeza lineal entrenada sobre caracteristicas congeladas |
| Parametros totales | No disponible (el backbone es `google/siglip2-base-patch16-224`; la cabeza es un adaptador lineal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (tarea de clasificacion de imagen; no aplica contexto textual) |
| Tipos de cuantizacion | No disponible (el head se distribuye en NumPy; el backbone depende de la libreria de SigLIP2) |
| Idiomas soportados | Arabe (ar) e ingles (en) en etiquetas/clases; la tarea es visual, no textual |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.npz` (arrays NumPy, sin pickle) para la cabeza; backbone `google/siglip2-base-patch16-224` aparte |

## Arquitectura y entrenamiento

SitrLens utiliza la arquitectura SigLIP2 (base-patch16-224) como extractor de caracteristicas visuales congelado. Sobre esas representaciones se entrena una cabeza de clasificacion lineal con 129 clases correspondientes a alimentos del Golfo, Arabia Saudi, Yemen, Levante, Jordania, Egipto, India, Asia, dulces y bebidas. La relacion con el modelo base es de tipo adaptador.

El entrenamiento se divide en dos grupos: 75 alimentos cuentan con fotos de entrenamiento reales, mientras que los 54 restantes se reconocen a partir de descripciones textuales (probablemente mediante alineamiento texto-imagen del propio SigLIP2) y no tienen metricas de precisión publicadas. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplico RLHF o DPO, lo cual es coherente con una cabeza lineal sobre features congeladas. Los creditos del dataset se detallan en el archivo ATTRIBUTION.md del repositorio de GitHub.

## Capacidades

- Clasificacion de imagenes de alimentos en 129 categorias (cocina saudí, del Golfo, yemeni, levantina, jordana, egipcia, india, asiatica, dulces y bebidas).
- Reconocimiento especifico de platos regionales arabes poco cubiertos por modelos genericos.
- Produccion de probabilidades Top-1 y Top-3 por imagen.
- Soporte multilingue para etiquetas y documentacion en arabe e ingles.
- Uso mediante cabeza lineal en NumPy, sin dependencias de pickle.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision adicional ni audio.
- No es un modelo generativo: no produce texto libre, solo etiquetas de clasificacion.

## Casos de uso

- Aplicaciones de diario nutricional: el usuario fotografia un plato y el modelo devuelve la categoria del alimento entre 129 clases, lo que permite estimar calorias o macronutrientes si se asocia a una base de datos nutricional.
- Registro dietetico en hospitales o clinicas en paises del Golfo: la especializacion en platos locales reduce los errores de clasificacion frente a modelos genericos entrenados en cocina occidental.
- Control de calidad en catering y cadenas de restauracion: verificar por imagen que un pedido entregado coincide con el plato solicitado (por ejemplo, distinguir variedades de kabsa, mansaf o shawarma).
- Investigacion epidemiológica dietary: procesar lotes de fotografias recogidas en estudios poblacionales sobre consumo alimentario en la peninsula arabiga y regiones vecinas.
- Aplicaciones moviles offline: al distribuirse la cabeza como `model.npz` sin pickle y sobre un backbone pequeno (SigLIP2-base), es viable integrarla en apps de telefono con inferencia en dispositivo.
- Partida base para modelos de recomendacion culinaria: usar las 129 categorias como features de entrada para un sistema de sugerencia de recetas o sustituciones dieteticas.
- Sistemas de etiquetado automatico de imagenes en plataformas de recetas o marketplaces de comida regional: clasificar fotos subidas por usuarios y enrutarlas a categorias correctas.
- Educacion o demostraciones: al estar construido como adaptador sobre SigLIP2, sirve como ejemplo reproducible de fine-tuning ligero para clasificacion visual multilingue.

## Benchmarks y rendimiento

| Metrica | Top-1 | Top-3 | Cobertura |
|---|---|---|---|
| Fotos similares | 78% | 89% | 75 alimentos con fotos de entrenamiento |
| Fuente no vista | 75% | 87% | 75 alimentos con fotos de entrenamiento |

Los 54 alimentos restantes se reconocen a partir de descripciones textuales y no tienen metricas publicadas. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Dado el backbone `google/siglip2-base-patch16-224` y una cabeza lineal muy pequena, la huella esperada es la del propio SigLIP2-base, pero no se documenta una cifra oficial.
- GPU recomendadas: no disponibles de forma oficial. Por tamano del backbone (base), es razonable esperar ejecucion en GPU consumer modernas (por ejemplo, RTX 3090, RTX 4090) y tambien en GPUs de datacenter como A100 o H100, aunque no hay mediciones publicadas.
- Cabida en GPU consumer: no confirmada explicitamente; depende del backbone SigLIP2-base y del runtime utilizado.
- Opciones de despliegue: no se documentan oficialmente. La cabeza se distribuye como `model.npz` y se usa junto al backbone `google/siglip2-base-patch16-224`; los runtimes estandar para SigLIP2 (por ejemplo, entornos de inferencia de transformers) son los aplicables, pero no se enumeran en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| SitrLens | No disponible (cabeza lineal sobre SigLIP2-base) | Imagen -> 129 clases | Apache 2.0 | Hugging Face + GitHub |
| `google/siglip2-base-patch16-224` (modelo base) | No disponible | Imagen-texto (zero-shot) | No disponible en la informacion | Hugging Face |
| Otros clasificadores de alimentos | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de rendimiento de alternativas comparables en la informacion proporcionada; la comparativa cuantitativa con modelos especificos de reconocimiento de alimentos no esta disponible.

## Limitaciones y advertencias

- Las metricas de precisión solo cubren 75 de los 129 alimentos (los que tienen fotos). Los otros 54 no estan medidos y su fiabilidad es desconocida.
- La propia model card advierte: "Not for food safety". No debe usarse para seguridad alimentaria.
- Los alergenos son una conjetura derivada del nombre del plato: una foto no muestra lo que hay dentro del plato.
- Riesgo de alucinacion/clasificacion erronea inherente a un clasificador lineal: platos visualmente similares (variantes regionales de arroz, guisos o dulces) pueden confundirse.
- Cobertura geografica y culinaria limitada a las 129 clases definidas; alimentos fuera de esa lista no se reconocen correctamente por diseno.
- Idiomas de etiquetas limitados a arabe e ingles; no hay soporte para otros idiomas.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes y un tamano de 0.0 GB, lo que sugiere una publicacion muy reciente y sin validacion comunitaria.
- Licencia Apache 2.0: permite uso comercial, pero no exime de la responsabilidad sobre la precision en seguridad alimentaria.
- Al publicarse el head como `model.npz` sin pickle, el despliegue depende de integrar manualmente el backbone SigLIP2-base; no se documenta un pipeline de extremo a extremo listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ZauuuiD/SitrLens
- Repositorio GitHub: https://github.com/Zauuuid/SitrLens
- Creditos de datos: https://github.com/Zauuuid/SitrLens/blob/main/ATTRIBUTION.md
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
