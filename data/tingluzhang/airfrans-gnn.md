# tingluzhang/airfrans-gnn

## Resumen

AirfRANS GraphSAGE surrogate es un modelo sustituto basado en redes neuronales de grafos (GNN) desarrollado por el usuario tingluzhang, diseñado para aproximar simulaciones de dinámica de fluidos computacional (CFD) alrededor de perfiles aerodinámicos bidimensionales. En concreto, predice los campos de velocidad, presión cinemática y viscosidad turbulenta sobre mallas de perfiles de la base de datos AirfRANS, evitando ejecutar un solver CFD completo para cada geometría nueva.

El modelo es una red GraphSAGE de 4 capas implementada con PyTorch Geometric (`SAGEConv`), con 32 canales ocultos y aproximadamente 5.000 parámetros, operando sobre un grafo de 8 vecinos más cercanos. Su relevancia radica en su extrema ligereza computacional frente a los solvers numéricos tradicionales, lo que lo hace atractivo como sustituto rápido en tareas de diseño aerodinámico iterativo, aunque su alcance está estrictamente limitado al dominio AirfRANS (perfiles 2D en un régimen de flujo concreto).

El repositorio incluye los artefactos de despliegue: `model.pt` con pesos y configuración, `normaliser.npz` para normalización de entradas y salidas, y 20 perfiles de test de AirfRANS con sus mallas, normales, máscara de pared y solución CFD de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Neural Network (GraphSAGE, 4 capas `SAGEConv`, 32 canales ocultos) |
| Parametros totales | ~5.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre grafos de malla) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | ODbL v1.0 |
| Formato de pesos | PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una red GraphSAGE de 4 capas con 32 canales ocultos, construida sobre un grafo de 8 vecinos más cercanos generado a partir de la malla de cada perfil. La entrada son características geométricas del nodo (posiciones de la malla, distancia a la pared, normales y máscara de superficie) y la salida son los campos de velocidad, presión cinemática y viscosidad turbulenta en cada nodo. Con ~5.000 parámetros, el modelo es un sustituto extremadamente compacto.

No se dispone de información detallada sobre el número de tokens de entrenamiento (no aplica), la composición exacta del dataset de entrenamiento, ni si se emplearon técnicas de regularización o ajuste fino específicas. El código de entrenamiento y evaluación está disponible en el repositorio de GitHub del autor (`TingluZ/airfrans-fno-gnn`), donde se pueden consultar los detalles del pipeline. La innovación principal es el uso de GraphSAGE como sustituto CFD de bajo coste sobre grafos k-NN, en lugar de operadores neuronales de Fourier (FNO) u otras arquitecturas más pesadas.

## Capacidades

- Predicción de campos de velocidad, presión cinemática y viscosidad turbulenta en nodos de malla de perfiles aerodinámicos 2D.
- Aproximación de soluciones CFD para geometrías de perfil dentro del dominio AirfRANS.
- Operación sobre grafos de 8 vecinos más cercanos con características geométricas (posiciones, distancia a pared, normales, máscara de superficie).
- Inferencia muy rápida y con huella de memoria mínima (~5.000 parámetros).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo numérico, no un LLM).
- No dispone de modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Diseño aerodinámico iterativo: el modelo puede evaluar rápidamente el campo de flujo alrededor de variantes de un perfil durante un bucle de optimización de forma, sustituyendo al solver CFD en las iteraciones intermedias y reservando el solver completo para la validación final.
- Exploración de espacio de diseño: con ~5.000 parámetros y grafo k-NN, permite barrer cientos de geometrías en minutos en una CPU, algo inviable con CFD tradicional, para prefiltrar candidatos antes de simulaciones de alta fidelidad.
- Generación de datasets sintéticos aumentados: puede producir campos aproximados para perfiles nuevos y usarlos como inicialización o como datos de aumento para entrenar modelos sustitutos más grandes.
- Prototipado educativo de GNN para CFD: el repositorio incluye 20 casos de test con solución CFD de referencia, lo que lo convierte en un banco de pruebas reproducible para experimentar con GraphSAGE en problemas de física.
- Integración en pipelines de ingeniería asistida: al ser un `model.pt` de PyTorch con normalizador incluido, puede embeberse en scripts de Python que reciban mallas y devuelvan campos de flujo aproximados para visualización o análisis de gradientes.
- Validación de metodologías de surrogate modeling: útil como baseline ligero frente a FNO u otras arquitecturas en estudios comparativos de operadores neuronales sobre AirfRANS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB (modelo de ~5.000 parámetros; el cuello de botella es el tamaño del grafo de la malla, no los pesos).
- GPU recomendadas: cualquier GPU con soporte PyTorch, incluidas GTX 1060, RTX 3060, RTX 4090, A100 o H100; el modelo es tan pequeño que la GPU no es imprescindible.
- Cabe en cualquier GPU de consumo e incluso en CPU; para mallas grandes la memoria vendrá determinada por el número de nodos y aristas del grafo.
- Opciones de despliegue: inferencia directa con PyTorch y PyTorch Geometric (`torch_geometric`); no se proporcionan artefactos GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| AirfRANS GraphSAGE (este) | ~5.000 | Grafos k-NN de mallas 2D AirfRANS | ODbL v1.0 | Hugging Face + GitHub |
| AirfRANS FNO (referencia del mismo autor) | no disponible | Operador neuronal de Fourier sobre AirfRANS | no disponible | Repositorio `TingluZ/airfrans-fno-gnn` |
| AirfRANS dataset (Bonnet et al., 2022) | no aplica (dataset) | CFD de perfiles 2D | ODbL v1.0 | GitHub `Extrality/AirfRANS` |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo solo es válido para perfiles aerodinámicos 2D del régimen y la distribución de AirfRANS; extrapolar a 3D, otros números de Reynolds o geometrías fuera de distribución no está garantizado.
- Sin métricas publicadas: no hay resultados de error (MAE, RMSE) en la información disponible, por lo que no se puede evaluar su precisión frente al solver CFD sin ejecutar la evaluación del repositorio.
- Riesgo de alucinación numérica: como todo surrogate, puede producir campos de flujo plausibles pero incorrectos en zonas de gradientes fuertes (capa límite, estela) si la malla o la geometría se alejan de las condiciones de entrenamiento.
- Licencia ODbL v1.0: es una licencia de base de datos abierta; su aplicación a pesos de modelo derivados de AirfRANS requiere revisar las obligaciones de atribución y share-alike antes de uso comercial.
- Dependencia de PyTorch Geometric: el despliegue requiere el stack de PyG, lo que añade complejidad frente a un modelo estándar de PyTorch.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni mantenimiento continuado; el autor debe considerarse el único punto de soporte.
- No es un modelo de lenguaje: no debe evaluarse con criterios de LLM (contexto, idiomas, tool calling); su utilidad es exclusivamente numérica y geométrica.

## Enlaces

- Hugging Face: https://huggingface.co/tingluzhang/airfrans-gnn
- Repositorio de código, entrenamiento y evaluación: https://github.com/TingluZ/airfrans-fno-gnn
- Paper AirfRANS (Bonnet et al., NeurIPS 2022): https://arxiv.org/abs/2212.07564
- Dataset AirfRANS: https://github.com/Extrality/AirfRANS
