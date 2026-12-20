# optiland/protolens

## Resumen

protolens 1.0 es un modelo generativo desarrollado por optiland que propone puntos de partida para disenos de lentes refractivas, esfericas y de simetria rotacional. Dado un numero F, un semiangulo de campo y una distancia focal, devuelve prescripciones validas y ordenadas por calidad, con vidrios de catalogo, listas para seguir optimizando en un programa de diseno optico. No es un modelo de lenguaje: es un generador de disenos opticos.

Tecnicamente combina un transformer de flow-matching condicional (ODE de Heun, 8 pasos en inferencia) sobre una rejilla fija de 40 ranuras de superficie con un transformer autorregresivo que actua como prior sobre la secuencia de superficies. Tras el muestreo aplica un pulido diferenciable por lotes (Adam), ajuste a vidrios de catalogo, refinamiento Levenberg-Marquardt de las mejores propuestas y un filtro Bloom para descartar duplicados cercanos.

Con 7.758.340 parametros y un bundle de 35 MB en safetensors float32, es relevante porque demuestra que un modelo generativo de menos de 10 millones de parametros, entrenado en una unica GPU de portatil (RTX 3070 Laptop) y ejecutable en CPU con un solo hilo, puede sustituir la fase de arranque manual del diseno de lentes con una tasa de exito del 97,6 % en su conjunto de prueba sellado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow-matching condicional (ODE de Heun, 8 pasos) sobre rejilla de 40 ranuras de superficie, mas transformer autorregresivo como prior sobre la secuencia de superficies |
| Parametros totales | 7.758.340 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; la condicion es un vector de parametros opticos: numero F, semiangulo de campo, numero de elementos, calidad solicitada y longitud de pista) |
| Tipos de cuantizacion | no disponible; el bundle se distribuye en safetensors float32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (codigo y pesos) |
| Formato de pesos | safetensors float32, tablas JSON y sumas SHA-256; bundle de 35 MB |

## Arquitectura y entrenamiento

El modelo es un generador condicional de flow-matching: un transformer que integra una ODE de Heun en 8 pasos sobre una representacion fija de 40 ranuras de superficie, cada una con curvatura, espesor e indice y dispersion del vidrio a distancia focal unitaria. Las condiciones de entrada son el numero F, el semiangulo de campo, el numero de elementos, la calidad solicitada y la longitud de pista. Emplea classifier-free guidance sobre la calidad con peso 1,5 y gradient guidance procedente de un trazado de rayos diferenciable con fuerza 0,5. Un transformer autorregresivo actua como prior sobre la secuencia de superficies con temperatura 0,8.

El pipeline de inferencia encadena muestreo, pulido diferenciable por lotes con Adam, ajuste a vidrios de catalogo, finalizacion, refinamiento Levenberg-Marquardt de los dos mejores disenos en el nivel `standard`, rescate de restricciones, comprobacion de casi duplicados con filtro Bloom, ordenacion por tamano de mancha con un termino suave de longitud de pista y seleccion por puntos mas lejanos. El entrenamiento se realizo sobre conjuntos de datos internos de prescripciones de lentes, en una unica GPU de portatil NVIDIA RTX 3070 Laptop. No se especifica el numero de tokens ni la composicion detallada del dataset, ni si hubo RLHF o DPO (no aplica en este dominio).

## Capacidades

- Generacion de puntos de partida para lentes refractivas esfericas y de simetria rotacional en el espectro visible (lineas F, d y C), con objeto en infinito.
- Cobertura de dominio: numero F de 0,95 a 16, semiangulo de campo de 2 a 80 grados, de 1 a 18 elementos (un doblete cementado cuenta 2).
- Devolucion de prescripciones validas y ordenadas por calidad como objetos `Optic` de Optiland, con vidrios de catalogo.
- Acepta peticiones fuera de dominio con aviso y marca `flags["out_of_domain"] = True`.
- Dos niveles de calidad: `fast` (pulido 50, finalizacion 20, sin Levenberg-Marquardt) y `standard` (pulido 200, finalizacion 60, Levenberg-Marquardt sobre los 2 mejores).
- Filtrado de casi duplicados mediante filtro Bloom y seleccion por puntos mas lejanos para diversificar candidatos.
- Ejecucion en CPU con un solo hilo, sin GPU.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Arranque de diseno de objetivos fotograficos: dada una especificacion (por ejemplo, F/2,8, semiangulo de 20 grados, focal de 50 mm), generar 8 candidatos ordenados y usarlos como semilla en un programa de diseno optico para optimizacion posterior.
- Exploracion de espacio de diseno en investigacion: barrer rejillas de numero F y semiangulo de campo para identificar regiones del dominio donde existen soluciones validas, aprovechando la metrica de cobertura del 98 % de especificaciones con al menos un diseno valido.
- Prototipado rapido de sistemas de una a tres lentes: el nivel `fast` (25-27 s en un hilo de CPU) permite previsualizar topologias antes de comprometer tiempo de optimizacion.
- Generacion de conjuntos de datos sinteticos para entrenar o validar otros optimizadores opticos: el modelo produce prescripciones con vidrios de catalogo y sin duplicados cercanos, utiles como inicializaciones diversas.
- Diseno de sistemas de campo amplio: el modelo cubre hasta 80 grados de semiangulo de campo, lo que permite obtener puntos de partida para objetivos gran angular, con la advertencia de que la esquina de campos muy amplios con numeros F bajos es debil.
- Integracion en pipelines de diseno optico automatizado: la API `protolens.design(F, half_field, focal, n=8)` devuelve objetos `Optic` de Optiland directamente, lo que facilita encadenar el modelo con analisis de tolerancias, recubrimientos o analisis de luz parasita en etapas posteriores.
- Educacion en optica: generar ejemplos de prescripciones validas para ilustrar conceptos de aberraciones y compromisos de diseno, con coste computacional nulo en GPU.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de prueba sellado de 247 consultas con la configuracion `standard` (pulido 200, finalizacion 60, Levenberg-Marquardt sobre los 2 mejores; 8 pasos de flow, guidance 0,5, temperatura de topologia 0,8). Los valores son la media de dos semillas de muestreo.

| Metrica | Resultado | Umbral |
|---|---|---|
| Exito en consultas retenidas (held-out success) | 0,976 | >= 0,95 |
| Rejilla con algun diseno valido (grid any valid) | 0,980 | >= 0,95 |
| Disenos validos entre los solicitados (grid valid@n) | 0,675 | >= 0,65 |
| Validez bruta antes de pulido (grid raw valid) | 0,430 | >= 0,40 |
| Mediana de mejor q en retenidas (radios de Airy) | 5,42 | <= 5,58 |
| Casi duplicados entre disenos devueltos | 0 de 5.708 candidatos validos | 0 |

Todos los umbrales se cumplen. El nivel `fast` es una previsualizacion rapida sin garantias de calidad declaradas. Latencia en un hilo de CPU con n = 8 en caliente: `fast` 25-27 s, `standard` 96-100 s; primera llamada en un proceso 35 s y 107 s, mas 2,4-3,1 s de importacion.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; la inferencia se ejecuta en CPU con un solo hilo y no necesita GPU.
- GPU recomendadas: no aplica para inferencia. El entrenamiento se realizo en una NVIDIA RTX 3070 Laptop.
- Cabe en cualquier consumer GPU o incluso en equipos sin GPU dedicada; el bundle ocupa 35 MB en disco.
- Opciones de despliegue: paquete Python `protolens` (`pip install protolens`), que fija la revision del repositorio y verifica el SHA-256 de cada archivo. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: en un hilo de CPU, n = 8, `fast` 25-27 s y `standard` 96-100 s en caliente; primera llamada 35 s y 107 s respectivamente, mas 2,4-3,1 s de importacion.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. protolens es un modelo generativo especifico del dominio de diseno optico, sin alternativas de codigo abierto identificadas en la informacion disponible para comparar parametros, contexto, rendimiento, licencia y disponibilidad.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| protolens 1.0 | 7.758.340 | no aplica | exito retenido 0,976; validez rejilla 0,980 | MIT | Hugging Face + PyPI |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo genera disenos esfericos, refractivos, en el espectro visible y con objeto en infinito. No soporta asfericas, espejos, elementos difractivos ni de indice gradual, ni zoom o configuraciones multiples.
- La esquina de campos muy amplios (semiangulo cercano a 80 grados) con numeros F por debajo de 6 es debil: espere pocos o ningun diseno valido en esa region.
- El error de frente de onda se evalua a la distancia focal solicitada y escala con ella.
- Alrededor del 98 % de las especificaciones de la rejilla devuelven al menos un diseno valido, pero solo 0,675 de los disenos solicitados son validos: pueden volver menos de `n` candidatos.
- Los disenos devueltos pueden ser largos si no se especifica `max_ttl` (se observan longitudes de pista de 4 a 9 veces la focal); los disenos largos se penalizan en la ordenacion, no se eliminan.
- Las semillas solo reproducen resultados con un numero fijo de hilos de torch y un dispositivo concreto.
- Los disenos proximos a los de entrenamiento se filtran con un filtro Bloom que detecta copias, no vecinos cercanos.
- Los disenos son puntos de partida, no disenos finales: no incluyen analisis de tolerancias, recubrimientos, luz parasita ni fabricacion.
- No deben usarse para decisiones criticas de seguridad sin verificacion independiente del rendimiento optico.
- Sesgos conocidos y riesgo de alucinacion en el sentido habitual de modelos de lenguaje: no aplica; el riesgo en este dominio es devolver disenos invalidos o fuera de dominio, mitigado por las banderas y la validacion del pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/optiland/protolens
- Repositorio de codigo: https://github.com/optiland/protolens
- Paquete Python: `pip install protolens`
