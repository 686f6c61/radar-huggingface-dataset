# oteam/nampnn

## Resumen

NA-MPNN es un modelo de redes neuronales de paso de mensajes (message-passing neural network, MPNN) autorregresivo para el diseno de secuencias con backbone fijo (inverse folding) en proteinas, ADN, ARN y ensamblajes de polimeros mixtos. El modelo original fue desarrollado por el laboratorio Baker (Andrew Kubaney, David Baker y colaboradores) y publicado en bioRxiv en 2025; la version distribuida en el Hub (`oteam/nampnn`) es una implementacion no oficial mantenida por el equipo de OFoldX.

El modelo resuelve un problema central en biologia computacional: dada una estructura tridimensional de un complejo proteina-acido nucleico, predecir la secuencia de residuos compatible con ese backbone. A diferencia de modelos de lenguaje generalistas, NA-MPNN opera sobre grafos geometricos de residuos polimericos y restringe la generacion a los tipos de polimero presentes en cada posicion. Con solo 2,3 millones de parametros, es un modelo muy compacto y especializado, pensado para integrarse en pipelines de diseno de proteinas y acidos nucleicos.

Su relevancia actual radica en que cubre conjuntamente proteinas, ADN y ARN en un unico modelo, algo poco comun en herramientas de inverse folding, y dispone de un checkpoint separado (`oteam/nampnn-specificity`) para prediccion de especificidad proteina-ADN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (MPNN) autorregresiva con encoder y decoder |
| Parametros totales | 2.303.480 (2,303 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre grafos de residuos, no sobre tokens de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biologico, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `ofoldx`) |

Especificaciones adicionales de la arquitectura, segun la model card: tamano de vocabulario 72, tamano oculto 128, 3 bloques de encoder, 3 bloques de decoder, 32 vecinos por residuo y 16 slots de atomos por residuo.

## Arquitectura y entrenamiento

NA-MPNN es una red de paso de mensajes sobre grafos geometricos. Cada residuo polimerico se representa como un nodo con informacion estructural (coordenadas y atomos del backbone), y las aristas conectan cada residuo con sus 32 vecinos mas cercanos. El modelo consta de 3 bloques de encoder y 3 de decoder, con un tamano oculto de 128 y un vocabulario de 72 simbolos que cubre aminoacidos, bases de ADN y bases de ARN. La generacion es autorregresiva: los residuos se decodifican secuencialmente y, en cada posicion, la identidad se restringe al tipo de polimero del residuo (proteina, ADN o ARN).

El entrenamiento se realizo sobre estructuras del PDB que contienen acidos nucleicos, con recuperacion de secuencia condicionada por la estructura, ruido en coordenadas y decodificacion opcional protein-first. El checkpoint de especificidad (`oteam/nampnn-specificity`) se entreno ademas con complejos proteina-ADN predichos y perfiles de union experimentales. La libreria OFoldX expone `smoothed_loss` para entrenamiento y fine-tuning. No se dispone de datos publicos sobre el numero exacto de tokens o estructuras de entrenamiento en la informacion proporcionada.

## Capacidades

- Diseno de secuencias de proteinas dado un backbone estructural (inverse folding).
- Diseno conjunto de secuencias de ADN y ARN en ensamblajes de polimeros mixtos.
- Puntuacion de secuencias existentes mediante log-verosimilitud negativa (NLL) en nats por residuo.
- Prediccion de especificidad proteina-ADN (checkpoint `nampnn-specificity`), devolviendo una probabilidad por base en cada posicion seleccionada.
- Decodificacion autorregresiva con orden configurable (`num_decoding_orders`) y control de semilla.
- Restriccion de identidades por tipo de polimero mediante `global_omit_tokens` (por ejemplo, excluir T/U con `"DNA_T"`).
- No dispone de capacidades de texto, vision, audio, tool calling ni agentes; es un modelo biologico especializado.

## Casos de uso

- Diseno de proteinas de novo: a partir de un backbone generado por un modelo de difusion estructural, NA-MPNN propone secuencias compatibles con la geometria, sirviendo como paso de inverse folding en pipelines de diseno.
- Ingenieria de complejos proteina-ADN: el modelo disena simultaneamente la secuencia proteica y la secuencia de ADN del complejo, util para disenar factores de transcripcion sinteticos o enzimas de union a ADN.
- Diseno de moleculas de ARN: permite generar secuencias de ARN compatibles con un backbone dado, relevante para el diseno de ribozimas o aptameros.
- Prediccion de especificidad proteina-ADN: con el checkpoint `nampnn-specificity`, se obtiene un perfil de probabilidades por base para evaluar que secuencias de ADN une una proteina, util en analisis de sitios de union.
- Puntuacion y filtrado de candidatos: mediante el pipeline de scoring, se calcula la NLL por residuo para rankear secuencias candidatas generadas por otros metodos y descartar las incompatibles con la estructura.
- Validacion de disenos experimentales: antes de sintetizar un complejo disenado, el modelo permite comprobar la coherencia secuencia-estructura y detectar posiciones problematicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. Con 2,3 millones de parametros, los pesos ocupan aproximadamente 9 MB en FP32 y unos 4,6 MB en FP16, por lo que el consumo dominado por el grafo estructural es minimo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores. Tambien puede ejecutarse en CPU para estructuras pequenas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna.
- Opciones de despliegue: la libreria oficial es `ofoldx` (`pip install ofoldx`), con pipelines `design` y `score`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|
| NA-MPNN (`oteam/nampnn`) | 2,3 M | Grafos de residuos; proteinas, ADN y ARN | AGPL-3.0 | Hugging Face (OFoldX) |
| ProteinMPNN | No disponible en esta ficha | Inverse folding de proteinas | No disponible | Repositorio Baker Lab |
| LigandMPNN | No disponible en esta ficha | Inverse folding con ligandos | No disponible | Repositorio Baker Lab |
| ESM-IF | No disponible en esta ficha | Inverse folding de proteinas | No disponible | Meta AI |

NA-MPNN se distingue de ProteinMPNN y ESM-IF por cubrir acidos nucleicos ademas de proteinas y por incluir un checkpoint de especificidad proteina-ADN. Los datos de parametros y licencias de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: la model card de `oteam/nampnn` fue escrita por el equipo OFoldX, no por los autores originales de NA-MPNN; pueden existir diferencias respecto al repositorio oficial `baker-laboratory/NA-MPNN`.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribucion de software derivado; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- Dependencia de la libreria `ofoldx`: el modelo no es utilizable con frameworks estandar como transformers; requiere instalar y mantener esa libreria.
- Sesgos de datos: entrenado sobre estructuras del PDB, por lo que hereda los sesgos de composicion y cobertura del banco de estructuras (sobrerrepresentacion de ciertas familias proteicas y de complejos cristalizados).
- Riesgo de disenos no funcionales: como todo modelo de inverse folding, predice secuencias compatibles con el backbone pero no garantiza plegamiento, estabilidad ni funcion biologica; se recomienda validacion experimental.
- Tokens compartidos para acidos nucleicos: en el modo por defecto, las bases de ARN se predicen con clases de ADN y se reconstruyen como residuos de ARN; `global_omit_tokens` usa nombres `DNA_` y rechaza nombres `RNA_`, lo que puede inducir confusion.
- Sin datos de benchmarks publicados en la informacion disponible, por lo que no es posible comparar su rendimiento cuantitativo con alternativas.
- No apto para tareas de lenguaje natural, vision ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/nampnn
- Checkpoint de especificidad: https://huggingface.co/oteam/nampnn-specificity
- Paper (bioRxiv): https://www.biorxiv.org/content/10.1101/2025.10.03.679414v2
- Repositorio oficial NA-MPNN: https://github.com/baker-laboratory/NA-MPNN
- Splits de entrenamiento y evaluacion: https://github.com/baker-laboratory/NA-MPNN/tree/main/splits
- Codigo OFoldX para NA-MPNN: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/nampnn
- Proyecto OFoldX: https://ofoldx.valtech.ai/
- Issues de OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
