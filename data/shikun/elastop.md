# Shikun/ElastOp

## Resumen

ElastOp es un modelo fundacional cientifico desarrollado por Shikun Chen que predice operadores gruesos (coarse operators) para simulaciones de ondas elasticas y equilibrio estatico en solidos heterogeneos. A diferencia de los modelos de lenguaje, no procesa texto: una red convolucional lee el mapa de log-rigidez a escala fina de un solido periodico heterogeneo y devuelve una matriz de rigidez simetrica definida positiva sobre una malla mas fina que la malla de desplazamiento de un solver pseudo-espectral grueso. El solver clasico, sin modificar, utiliza ese operador para producir la prediccion.

La relevancia tecnica reside en que la red no ve cargas ni campos de onda, por lo que un unico conjunto de pesos sirve para cualquier carga, estado inicial, horizonte temporal y tamano de dominio, cubriendo tanto elastodinamica como equilibrio estatico. En el split de test bidimensional, el modelo por defecto (`2d-n64-p2`) alcanza un error relativo del 0,96 %, frente al 4,80 % de la mejor regla clasica de coeficientes y el 3,43 % del mejor de cuatro modelos de campo aprendidos. El repositorio ocupa 0,1 GB e incluye pesos en `safetensors` para configuraciones en dos y tres dimensiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional (mapa de log-rigidez a operador de rigidez SPD) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de operadores fisicos, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/INT8 documentadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (state dict de PyTorch) |

Variantes publicadas:

| Carpeta | Incognitas / malla de rigidez | Entrada | Error de test |
|---|---|---|---|
| `2d-n64-p2` | 64² / 128² | mapa 512² de log-rigidez | 0,96 % |
| `2d-n64-p2-seed1`, `2d-n64-p2-seed2` | 64² / 128² | 512² | 0,95 %, 0,95 % |
| `2d-n64-p1.5` | 64² / 96² | 512² | 1,08 % |
| `2d-n64-p1.25` | 64² / 80² | 512² | 1,31 % |
| `2d-n64-p1` | 64² / 64² | 512² | 2,66 % |
| `2d-n32-p2` | 32² / 64² | 512² | 3,34 % |
| `3d-n32-p1.5` | 32³ / 48³ | 128³ | 1,08 % |
| `3d-n32-p1.25` | 32³ / 40³ | 128³ | 1,15 % |

## Arquitectura y entrenamiento

El modelo es una red convolucional que actua como un coarse-graining aprendido: recibe el mapa de log-modulo de Young a escala fina y emite un operador de rigidez simetrico definido positivo sobre una malla mas fina que la malla de desplazamiento del solver pseudo-espectral grueso. El solver clasico se mantiene sin cambios y consume ese operador, de modo que la red solo aprende la parte de la fisica que el solver grueso no puede resolver directamente. Al no depender de la carga ni del campo de onda, los pesos son reutilizables en cualquier escenario de carga, condicion inicial, horizonte temporal y tamano de dominio, y tambien en equilibrio estatico.

El entrenamiento se realizo con trayectorias de ondas elasticas generadas desde el reposo por fuerzas volumetricas en medios periodicos aleatorios (bifasicos, multinivel y suaves), calculadas con un solver pseudo-espectral sobre mallas de 512² nodos en dos dimensiones (3218 trayectorias de entrenamiento) y 128³ nodos en tres dimensiones (360 trayectorias). Los datos se generan con los scripts del repositorio y no se alojan en Hugging Face. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo esperable en un modelo de fisica computacional.

## Capacidades

- Prediccion de operadores gruesos de rigidez (matrices SPD) para solidos elasticos heterogeneos periodicos.
- Simulacion de elastodinamica (propagacion de ondas) y de equilibrio estatico con el mismo conjunto de pesos.
- Generalizacion a cualquier carga, estado inicial, horizonte temporal y tamano de dominio, ya que la red no ve cargas ni campos de onda.
- Soporte de medios bifasicos, multinivel y suaves, con contraste de rigidez hasta 50 en 2D y hasta 20 en 3D dentro del rango de entrenamiento.
- Integracion con solvers pseudo-espectrales clasicos sin modificar el solver.
- Modelos separados para 2D y 3D, con distintas relaciones de refinamiento entre malla de solucion y malla de rigidez (`p` de 1 a 2).
- No dispone de tool calling, agentes, capacidades multilingues ni vision: es un modelo de machine learning cientifico.

## Casos de uso

- Simulacion sismica en medios estratificados: el modelo predice el operador grueso a partir del mapa de rigidez del subsuelo y el solver pseudo-espectral propaga las ondas con un coste por paso temporal menor que resolver la malla fina, manteniendo errores por debajo del 1 % en contraste moderado.
- Diseno de metamateriales y estructuras periodicas: permite evaluar rapidamente la respuesta dinamica de celdas unitarias con inclusiones de distinta rigidez sin reentrenar, porque los pesos son independientes de la carga y del horizonte temporal.
- Analisis de equilibrio estatico en solidos heterogeneos: el mismo operador sirve para resolver problemas estaticos, util en calculo de tensiones de componentes con microestructura conocida.
- Generacion de datos sinteticos para entrenar otros modelos: al ser un solver acelerado y diferenciable, puede producir trayectorias de ondas a bajo coste para aumentar datasets de aprendizaje automatico cientifico.
- Prototipado de pipelines de homogeneizacion: aunque la rigidez efectiva se predice con menos precision que con homogeneizacion no periodica, el modelo sirve como estimador rapido inicial en exploraciones de parametros.
- Investigacion en coarse-graining aprendido: las variantes con distinto `p` (1, 1.25, 1.5, 2) permiten estudiar el compromiso entre coste por paso temporal y error, con errores documentados de 2,66 % a 0,96 % en 2D.
- Validacion de solvers en 3D: la variante `3d-n32-p1.5` (error 1,08 %) permite simular dominios cubicos de 32³ incognitas con malla de rigidez 48³, adecuada para estudios de propagacion en volumen.

## Benchmarks y rendimiento

| Modelo / metodo | Error relativo de test (2D) |
|---|---|
| ElastOp `2d-n64-p2` (por defecto) | 0,96 % |
| ElastOp `2d-n64-p2-seed1` / `seed2` | 0,95 % / 0,95 % |
| ElastOp `2d-n64-p1.5` | 1,08 % |
| ElastOp `2d-n64-p1.25` | 1,31 % |
| ElastOp `2d-n64-p1` | 2,66 % |
| ElastOp `2d-n32-p2` | 3,34 % |
| Mejor regla clasica de coeficientes | 4,80 % |
| Mejor de cuatro modelos de campo aprendidos | 3,43 % |

En 3D, `3d-n32-p1.5` obtiene 1,08 % y `3d-n32-p1.25` obtiene 1,15 %. El error se mide como error relativo de velocidad y deformacion en la malla de solucion respecto a la solucion fina filtrada, promediado sobre la trayectoria, en medios no usados en entrenamiento (184 trayectorias en 2D con contraste hasta 50; 64 en 3D con contraste hasta 20). No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,1 GB, por lo que los pesos caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el quickstart usa `--device cuda:0`, y el modelo es lo bastante pequeno para ejecutarse en GPUs de gama media o incluso en CPU para pruebas.
- Cabe en GPU consumer: si, dado el tamano del repositorio (0,1 GB) y que la red es convolucional sobre mapas de 512² (2D) o 128³ (3D); la variante 3D requiere mas memoria por el volumen de la malla.
- Opciones de despliegue: PyTorch nativo mediante los scripts del repositorio (`examples/quickstart.py`, `scripts/download_weights.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo / metodo | Tipo | Error de test (2D) | Licencia | Disponibilidad |
|---|---|---|---|---|
| ElastOp `2d-n64-p2` | Red convolucional + solver pseudo-espectral | 0,96 % | MIT | Pesos en Hugging Face, codigo en GitHub |
| Mejor regla clasica de coeficientes | Metodo clasico | 4,80 % | no aplica | Implementado en el repositorio |
| Mejor de cuatro modelos de campo aprendidos | Modelos aprendidos de campo | 3,43 % | no disponible | Comparados en el paper |

No se dispone de datos sobre otros modelos fundacionales de mecanica de solidos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominios periodicos unicamente: no cubre geometrias no periodicas ni condiciones de contorno arbitrarias.
- Medios lineales isotropos a escala fina, con coeficiente de Poisson 0,3 y densidad unitaria; fuera de ese regimen la validez no esta garantizada.
- Las interfaces deben estar resueltas por la malla fina de entrada.
- Las cargas deben ser lentas respecto a los modos sub-malla; cargas rapidas pueden degradar la precision.
- El error crece con el contraste de rigidez: 0,14 % por debajo de contraste 3, 2,3 % entre 25 y 50, y 7,2 % entre 50 y 100, fuera del rango de entrenamiento.
- Por debajo de un error de aproximadamente 1 %, un solver clasico sobre malla mas fina resulta mas barato que el operador aprendido.
- La rigidez efectiva (homogeneizada) de una celda se predice con menos precision que con homogeneizacion no periodica.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, vision ni tool calling; no aplican sesgos linguisticos ni riesgo de alucinacion en el sentido habitual, aunque si existe riesgo de extrapolacion incorrecta fuera del regimen fisico entrenado.
- Licencia MIT: permite uso comercial sin restricciones significativas, siempre que se conserve el aviso de copyright.

## Enlaces

- Hugging Face: https://huggingface.co/Shikun/ElastOp
- Repositorio de codigo: https://github.com/redcican/ElastOp
- Cita del autor: Chen, Shikun (2026), "A foundation model that predicts coarse operators for waves and equilibrium in heterogeneous elastic solids", manuscrito en preparacion.
