# pivonka/openrange-pasture-photo-v1

## Resumen

`pivonka/openrange-pasture-photo-v1` es un modelo de regresion visual que estima la biomasa de pasto seco (en kg por hectarea) a partir de fotografias cenitales en color tomadas con dron o avioneta, sin necesidad de cortar ni pesar muestras de campo. Lo desarrolla el usuario pivonka y se apoya en un backbone congelado `facebook/dinov2-small` (DINOv2 ViT-S/14) sobre el que se aplica un cabezal de regresion entrenado con pares foto-medicion.

El modelo resuelve un problema de teledeteccion aplicada a la gestion de pastos: estimar carga de biomasa para planificar el pastoreo. Su relevancia es metodologica mas que de rendimiento: la propia model card documenta con honestidad que en el test final el error por parcela fue de 1.055 kg/ha, comparable al de una formula simple basada en color, y que en fotos de drones reales no supero a una prediccion constante.

Se distribuye como un fichero de pesos `.npz` (0,0 GB en el repositorio) que requiere el paquete Python `openrange` y los pesos de DINOv2 ViT-S/14 descargados aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 ViT-S/14) congelado + cabezal de regresion sobre caracteristicas extraidas de cuatro versiones de cada imagen |
| Parametros totales | no disponible (backbone DINOv2 ViT-S/14, aproximadamente 21 M; el cabezal no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagenes de al menos 14 m de lado con pixeles de 10 cm) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npz` (`photo_v1.npz`, `photo_map_v1.npz`, `photo_map_v1_no_day.npz`) |

## Arquitectura y entrenamiento

El modelo congela un backbone DINOv2 ViT-S/14 (`facebook/dinov2-small`) y procesa cada fotografia en cuatro variantes, combinando caracteristicas de color y textura, para alimentar un cabezal de regresion que devuelve una estimacion en kg/ha junto con un intervalo del 80 %. Existen dos variantes para mapas con pixeles de 0,5 m: una que incorpora el dia del ano como variable de entrada (`photo_map_v1.npz`) y otra que no (`photo_map_v1_no_day.npz`).

El entrenamiento se realizo sobre fotos tomadas desde avioneta con una verdad de referencia consistente en una franja cortada, secada y pesada de 0,1 x 2 m por foto. El conjunto principal de evaluacion procede de las Grandes Llanuras (323 fotos, 26 vuelos, seis localidades), complementado con seis localidades nuevas en Arizona, Utah, Virginia, California y Wyoming (185 fotos, 23 vuelos) y un test final bloqueado con dos localidades (Konza, Kansas, y Jornada, Nuevo Mexico; 83 fotos, 13 vuelos). No se documenta el numero total de tokens ni si hubo tecnicas de ajuste fino adicionales mas alla del entrenamiento del cabezal.

## Capacidades

- Regresion de biomasa de pasto seco expresada en kg/ha a partir de imagenes cenitales en color.
- Estimacion de intervalo del 80 % para una franja pequena en el centro de la imagen; para el promedio de un area se indica la formula `kg +- 1.28 x 2 x 11.4 x raiz(kg)`.
- Identificacion del tercio de parcelas de un vuelo con mayor biomasa (25 % por encima de la media del vuelo, aunque el tercio mas verde obtiene un resultado similar).
- Procesamiento por vuelo completo (todas las imagenes de un vuelo se pasan juntas).
- Variante con variable de dia del ano para mapas de pixeles de 0,5 m.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni generacion de texto: es exclusivamente un modelo de vision para regresion.

## Casos de uso

- Planificacion de pastoreo en explotaciones ganaderas: comparar la biomasa estimada entre distintas parcelas de una misma finca para decidir el orden de rotacion, usando el modelo como indicador relativo y no como valor absoluto.
- Seguimiento de la evolucion estacional de una parcela: repetir la inferencia sobre vuelos mensuales de la misma zona para observar tendencias, teniendo en cuenta que el modelo solo fue entrenado de mayo a agosto.
- Priorizacion de zonas de muestreo: usar el tercio de parcelas señalado como mas productivo para dirigir el corte manual de verificacion, reduciendo el numero de muestras fisicas necesarias.
- Investigacion en teledeteccion de pastizales: emplear el modelo como linea base reproducible frente a formulas de color simples (verdosidad, brillo y dia del ano), que en el test final obtuvieron errores comparables.
- Integracion en pipelines de procesamiento de imagenes de dron: el paquete `openrange` y el script `example.py` permiten procesar carpetas de fotos de forma automatizada sobre CPU.
- Estimacion rapida de biomasa en zonas sin acceso a laboratorio: cuando no es posible secar y pesar muestras, el modelo ofrece una primera aproximacion con intervalos amplios que deben interpretarse con cautela.
- Deteccion de zonas de exclusion: la funcion `photo_map.beside` permite descartar carreteras, suelo desnudo y copas de arboles antes de la estimacion.

## Benchmarks y rendimiento

Error en kg/ha (raiz del error cuadratico medio, todas las localidades con el mismo peso). Verdad de referencia: una franja cortada, secada y pesada de 0,1 x 2 m por foto.

| Conjunto | Por parcela | Media de un vuelo | Prediccion constante (parcela, vuelo) |
|---|---|---|---|
| Seis localidades excluidas una a una: 323 fotos, 26 vuelos (Grandes Llanuras) | 955 | 646 | 1.439, 1.113 |
| De estas, las dos localidades del sur excluidas juntas | 966 | 497 | 1.203, 739 |
| Seis localidades nuevas, evaluadas una vez: 185 fotos, 23 vuelos (Arizona, Utah, Virginia, California, Wyoming) | 1.104 | 871 | 1.480, 1.136 |
| Test final, dos localidades bloqueadas, evaluadas una vez: 83 fotos, 13 vuelos (Konza, Kansas; Jornada, Nuevo Mexico) | 1.055 | 596 | 1.390, 1.203 |

Resultados sobre fotos de drones reales (sin ajuste):

| Conjunto | v1 | Prediccion constante 1.902 | Orden de las localidades |
|---|---|---|---|
| Senegal, septiembre y octubre de 2020: 39 localidades | 1.227 | 1.343 | 0,62 |
| Senegal, octubre de 2018: 27 parcelas de un rancho | 1.547 | 1.496 | 0,81 |
| Ocho campanas en siete pastizales de tres continentes, 135 cuadrados de medio metro | 4.026 | 3.086 | -0,36 |

En el test final, una formula con dos numeros de color y la fecha obtuvo 958 por parcela y 445 por vuelo, diferencia no demostrada frente a v1. El intervalo del 80 % contuvo el valor real en 9 de 9 vuelos del test final y en 37 de 41 vuelos con la anchura aprendida en otras localidades. El error irreducible de una sola franja es de aproximadamente 660 kg/ha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el backbone DINOv2 ViT-S/14 tiene aproximadamente 21 M de parametros, por lo que la inferencia en precision completa es viable en GPU de consumo.
- GPU recomendadas: el ejemplo de la model card ejecuta el backbone en CPU (`vit.load("dinov2_vits14_pretrain.pth", "cpu")`), lo que indica que no se requiere GPU dedicada.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos unos pocos GB de VRAM; tambien funciona en CPU.
- Opciones de despliegue: paquete Python `openrange` (modulos `openrange.pasture.photo_model` y `openrange.pasture.vit`) y script `example.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pivonka/openrange-pasture-photo-v1` | no disponible (backbone DINOv2 ViT-S/14) | no aplica | Error de 955-1.104 kg/ha por parcela en evaluacion aerea; no supera a una prediccion constante en drones reales | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Formula de color (verdosidad, brillo y dia del ano) | 0 | no aplica | 958 kg/ha por parcela y 445 por vuelo en el test final | no aplica | Implementacion manual |
| Prediccion constante (media del conjunto) | 0 | no aplica | 1.390 kg/ha por parcela y 1.203 por vuelo en el test final | no aplica | Implementacion manual |

No se dispone de informacion sobre otros modelos de estimacion de biomasa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- En el test final el modelo no demostro ser mejor que una formula simple de color y fecha; la diferencia entre ambos no esta probada.
- En fotos de drones reales (Senegal y el conjunto de tres continentes) no se demostro superior a una prediccion constante de 1.902 kg/ha.
- Sesgo en pastizales secos y ralos: los vuelos con menos de 800 kg/ha se sobreestiman entre 450 y 750 kg/ha.
- Sesgo en pastizales densos: por encima de aproximadamente 4.000 kg/ha el modelo predice alrededor de 3.400 kg/ha.
- El modelo no detecta cuando esta extrapolando: ni el clima, ni la cosecha habitual, ni el aspecto de la imagen, ni la dispersion interna de sus componentes indican de antemano donde el error sera mayor.
- El dia del ano afecta mucho al resultado y el entrenamiento solo cubre de mayo a agosto; las pruebas fuera de ese rango dieron resultados contradictorios (mejor con dia del ano en 9 vuelos NEON y 39 localidades de Senegal 2020; mejor sin el en 27 parcelas de un rancho de Senegal 2018). El rango de confianza combinado de ambas variantes cubrio 62 de 75 promedios.
- El pasto verde corto de primavera se confunde con pasto alto desde arriba.
- Carreteras, suelo desnudo y copas de arboles se interpretan como pasto denso; deben excluirse previamente con `photo_map.beside`.
- Solo cuenta pasto y hierbas del ano en curso; el pasto muerto antiguo se separo antes del pesaje y no esta modelado.
- El intervalo del 80 % es amplio: donde predice 1.700 kg/ha, el promedio real del area esta entre 500 y 2.900 en el 80 % de los casos.
- No es adecuado para decidir por si solo la duracion del pastoreo de un rebano.
- El codigo de inferencia (`openrange`) no esta incluido en el repositorio, y los pesos del backbone DINOv2 deben descargarse por separado.
- Licencia Apache 2.0, sin restricciones documentadas para uso comercial, pero sin garantias de precision en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pivonka/openrange-pasture-photo-v1
- Modelo base DINOv2: https://huggingface.co/facebook/dinov2-small
- Repositorio DINOv2 (Meta AI): https://github.com/facebookresearch/dinov2
