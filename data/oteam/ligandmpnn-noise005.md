# oteam/ligandmpnn-noise005

## Resumen

LigandMPNN (variante `noise005`) es una implementación no oficial, distribuida por el equipo OFoldX, del modelo de diseño de secuencias de proteínas presentado por Dauparas et al. en *Nature Methods* (2025). Se trata de una red neuronal de paso de mensajes (message-passing neural network) autorregresiva que resuelve la tarea de *inverse folding*: dada una estructura 3D de proteína fija (backbone), genera la secuencia de aminoácidos que la adoptaría. Su particularidad frente a modelos previos como ProteinMPNN es que incorpora explícitamente el contexto atómico no proteico —ligandos, ácidos nucleicos, iones metálicos— en la generación de secuencias.

El modelo es deliberadamente compacto: 2.631.800 parámetros totales según los pesos en safetensors, con un tamaño oculto de 128 y solo 3 bloques de encoder, 2 de contexto atómico, 2 de contexto y 3 de decoder. Esto lo hace extremadamente ligero en comparación con los grandes modelos de lenguaje, y su ejecución es viable en CPU para estructuras de tamaño moderado.

La variante `noise005` se distingue de sus hermanas (`noise010`, `noise020`, `noise030`) por el nivel de ruido aplicado a las coordenadas durante el entrenamiento: 0,05 Å. Este parámetro controla el compromiso entre robustez frente a imprecisión estructural y fidelidad al backbone de entrada, un aspecto crítico cuando las estructuras provienen de predicciones (AlphaFold, Boltz) en lugar de cristalografía experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes autorregresiva con contexto atómico (encoder 3 bloques, atom-context 2, context 2, decoder 3) |
| Parametros totales | 2.631.800 (2,632 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana local de 32 vecinos y 25 átomos de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Tamano oculto | 128 |
| Vecinos por nodo | 32 |
| Atomos de contexto | 25 |
| Ruido de coordenadas en entrenamiento | 0,05 Å |
| Libreria | ofoldx |

## Arquitectura y entrenamiento

LigandMPNN es una red de paso de mensajes sobre grafos de residuos y átomos. El encoder procesa el backbone proteico; los bloques de contexto atómico integran los átomos no proteicos cercanos (ligandos, metales, ácidos nucleicos) mediante un mecanismo de atención sobre un conjunto fijo de 25 átomos de contexto; los bloques de contexto y el decoder autorregresivo generan la secuencia residuo a residuo, condicionada por los 32 vecinos más próximos en cada paso. La generación es autorregresiva: cada aminoácido se predice condicionado por los ya asignados, lo que permite además calcular verosimilitudes (NLL en nats por residuo) para scoring de secuencias existentes.

El entrenamiento se realizó sobre ensamblados proteicos del PDB disponibles hasta el 16 de diciembre de 2022, incluyendo estructuras con ligandos, ácidos nucleicos y metales, con clustering de secuencias al 30 % de identidad. La tarea de entrenamiento es la recuperación de secuencia (*sequence recovery*) a partir de la geometría del backbone, con perturbaciones de coordenadas para aumentar la robustez. En esta variante concreta, la perturbación aplicada es de 0,05 Å, la más baja de la familia, lo que la orienta a estructuras de alta calidad experimental.

## Capacidades

- Diseño de secuencias de proteínas (*inverse folding*) condicionado por backbone fijo.
- Integración de contexto atómico no proteico: ligandos, iones metálicos, ácidos nucleicos y otros heteroátomos.
- Scoring de secuencias existentes mediante log-verosimilitud negativa (NLL) en nats por residuo, con múltiples órdenes de decodificación (`num_decoding_orders`).
- Generación de múltiples candidatos de secuencia por estructura con control de semilla.
- Combinación con un empaquetador de cadenas laterales (MPNN Packer) para producir coordenadas de side-chain tras el diseño.
- Diseño orientado a interfaces y sitios de unión gracias al condicionamiento por contexto químico local.
- No soporta tool calling, agentes, ni capacidades multilingües: es un modelo especializado de biología estructural.

## Casos de uso

- Rediseño de sitios de unión en enzimas: dado un backbone con un ligando o cofactor posicionado, el modelo genera secuencias que acomodan el bolsillo de unión, útil para ingeniería de especificidad de sustrato.
- Estabilización de estructuras predichas por AlphaFold: con ruido de entrenamiento bajo (0,05 Å), el modelo es adecuado para rediseñar secuencias sobre backbones experimentales de alta resolución.
- Diseño de proteínas de unión a metales: el contexto atómico explícito permite generar secuencias que coordinan iones (Zn, Fe, Ca) en geometrías compatibles con el backbone dado.
- Scoring de variantes en pipelines de cribado: calcular NLL por residuo para clasificar mutantes o secuencias candidatas generadas por otros métodos antes de validación experimental.
- Diseño de interfaces proteína-ácido nucleico: el modelo condiciona sobre átomos de ADN/ARN, permitiendo generar secuencias en dominios de unión a nucleic acids.
- Integración en flujos de diseño computacional de fármacos: combinar el diseño de secuencia con el empaquetado de side-chains para producir modelos completos listos para docking o dinámica molecular.
- Filtrado en bibliotecas de diseño de novo: usar el scoring del modelo como criterio de plausibilidad estructural antes de sintetizar candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 2,63 M de parámetros y opera sobre grafos locales de 32 vecinos.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 son más que suficientes.
- Cabe en cualquier GPU de consumo e incluso en CPU para estructuras de tamaño moderado.
- Opciones de despliegue: la librería `ofoldx` (pip install ofoldx) es la vía oficial de esta implementación; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LigandMPNN noise005 (este) | 2,63 M | 32 vecinos / 25 atomos | Inverse folding con contexto atomico | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN | No disponible en la informacion | No disponible | Inverse folding solo proteico | No disponible | Repositorio original (Dauparas) |
| LigandMPNN oficial (dauparas) | No disponible en la informacion | No disponible | Inverse folding con contexto atomico | No disponible | GitHub dauparas/LigandMPNN |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- Implementación no oficial: el equipo OFoldX no es el autor original del modelo; los pesos y la implementación pueden diferir del repositorio de referencia de Dauparas et al.
- Licencia AGPL-3.0: el uso comercial en servicios en red exige liberar el código fuente derivado bajo la misma licencia; revisar implicaciones antes de integrar en productos propietarios.
- Dependencia de la librería `ofoldx`: los pesos no son directamente utilizables con frameworks estándar (PyTorch puro, Transformers); requieren la librería específica.
- El ruido de 0,05 Å es el más bajo de la familia, lo que puede reducir la robustez frente a backbones imprecisos o generados por predicción; para estructuras ruidosas conviene evaluar variantes con mayor ruido.
- Modelo especializado: no es un modelo de lenguaje; no genera texto, no razona en lenguaje natural ni soporta instrucciones.
- Riesgo de sobreajuste a la distribución del PDB hasta 2022; estructuras con química novedosa o ligandos no representados pueden degradar la calidad del diseño.
- No se documentan sesgos en el sentido sociolingüístico, pero sí un sesgo hacia la química y geometrías presentes en el PDB.
- Sin datos publicados de benchmarks en esta ficha; la evaluación de calidad debe hacerse empíricamente en el dominio de aplicación.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/ligandmpnn-noise005
- Variante noise010: https://huggingface.co/oteam/ligandmpnn-noise010
- Variante noise010 (alias): https://huggingface.co/oteam/ligandmpnn
- Variante noise020: https://huggingface.co/oteam/ligandmpnn-noise020
- Variante noise030: https://huggingface.co/oteam/ligandmpnn-noise030
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/ligandmpnn
- Repositorio original: https://github.com/dauparas/LigandMPNN
- Paper: https://doi.org/10.1038/s41592-025-02626-1
- Documentacion OFoldX: https://ofoldx.valtech.ai/
- Guia de pipelines: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
- Licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- Issues OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
