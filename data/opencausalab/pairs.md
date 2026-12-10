# OpenCausaLab/PAIRS

## Resumen

PAIRS (Pretrained Action Adapters) es un conjunto de adaptadores de accion continua preentrenados que acompanan al articulo "PAIRS: Causal Adaptation of World Model Agents through Test-time Paired Action Attribution", desarrollado por OpenCausaLab (Hanrui Xu, Zongji Yu, Bo Peng, Yingjun Shang, Run Liu, Chen Gong y Chaochao Lu). No se trata de un modelo de lenguaje, sino de un componente de adaptacion en tiempo de test para agentes basados en modelos del mundo (world models) en entornos de control continuo. El repositorio contiene 24 checkpoints de adaptadores verificados, distribuidos en 8 benchmarks de control continuo (`pusht`, `PushCube`, `Door`, `drawer-open-v2`, `button-press-v2`, `reacher`, `tworoom`, `cube`) y 3 semillas de entrenamiento.

El problema que resuelve es la degradacion de los agentes basados en world models cuando la dinamica del entorno cambia respecto a la distribucion de entrenamiento (atenuacion de acciones, retardos, rotaciones). PAIRS aplica una atribucion causal de acciones emparejadas para adaptar el plan fisico generado por el modelo del mundo, preservando el rendimiento en el entorno nominal. En la evaluacion cerrada a 3 semillas, el promedio de 8 tareas pasa de un 43,5 % con el modelo congelado a un 69,6 % en escenarios con desplazamiento, con una perdida de solo 0,9 puntos porcentuales en el entorno nominal (78,3 %).

La relevancia actual radica en que ofrece un mecanismo de adaptacion en tiempo de inferencia sin reentrenamiento del world model subyacente, con checkpoints pequenos y verificables criptograficamente (SHA256SUMS) y con informes de calibracion por semilla. El repositorio de Hugging Face tiene un tamano de 0,0 GB declarado, lo que sugiere que los pesos son ligeros y adecuados para integrarse en pipelines de robotica existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de accion continua sobre modelos del mundo (world models) para control continuo; atribucion causal de acciones emparejadas en tiempo de test |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `adapter.pt`, formato PyTorch) |
| Idiomas soportados | no aplica (modelo de control robotico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), cargados mediante `pairs.load_adapter` |

## Arquitectura y entrenamiento

PAIRS no es un transformer generativo ni un modelo de lenguaje. Se compone de adaptadores que operan sobre las features y los planes fisicos producidos por un world model base (referido en la model card como LE-WM cuando esta congelado). El mecanismo central es la atribucion causal de acciones emparejadas en tiempo de test: se comparan pares de acciones para estimar el efecto causal del desplazamiento de dinamica y se corrige el plan fisico antes de ejecutarlo. La interfaz publica es `adapter.adapt_physical_plan(raw_feature, base_plan)`, que recibe la feature cruda del world model y el plan base y devuelve un plan adaptado.

El entrenamiento se realizo por tarea y semilla, con 24 checkpoints verificados (8 tareas x 3 semillas), acompanados de `fit_report.json` por semilla, sumas criptograficas SHA256 y resumenes de evaluacion en bucle cerrado. La model card incluye una "gate" de calibracion con AUROC por tarea que decide cuando aplicar la adaptacion o abstenerse; por ejemplo, en `PushCube` (AUROC 0,491) y `Door` (AUROC 0,273) el sistema se abstiene, mientras que en `pusht` (0,962) y `button-press-v2` (0,953) la compuerta es muy fiable. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO, ya que no aplica a este tipo de modelo.

## Capacidades

- Adaptacion de planes de accion continua en entornos con desplazamiento de dinamica (atenuacion, retardo, rotacion).
- Atribucion causal de acciones emparejadas para estimar y corregir el efecto del cambio de dinamica.
- Compuerta de calibracion (gate) que decide entre adaptar o abstenerse segun la fiabilidad estimada.
- Preservacion del rendimiento nominal: la media de 8 tareas solo cae 0,9 pp respecto al modelo congelado en el entorno nominal.
- Integracion con world models existentes mediante una API de dos funciones (`load_adapter`, `adapt_physical_plan`).
- Soporte para 8 benchmarks de control continuo: `pusht`, `PushCube`, `Door`, `drawer-open-v2`, `button-press-v2`, `reacher`, `tworoom` y `cube`.
- Reproducibilidad por semilla con checkpoints verificados y sumas SHA256.
- No soporta tool calling, function calling, agentes multi-paso linguisticos, vision ni audio, al no ser un modelo de lenguaje.

## Casos de uso

- Robotica de manipulacion con incertidumbre de dinamica: en tareas como `pusht` o `drawer-open-v2`, el adaptador corrige el plan fisico cuando la friccion o la masa del objeto cambian respecto al entrenamiento, pasando de un 10 % a un 66,7 % en `pusht` con atenuacion 0,5x.
- Despliegue de agentes basados en world models en produccion: la compuerta de calibracion permite activar la adaptacion solo cuando la AUROC indica fiabilidad, evitando degradar el rendimiento en entornos donde el modelo base ya funciona bien (`PushCube`, `Door`).
- Simulacion a realidad (sim-to-real): los adaptadores entrenados en simuladores de control continuo pueden transferirse a un robot real cuyo modelo del mundo se haya entrenado en simulacion, aplicando la correccion en tiempo de inferencia sin reentrenar.
- Control de brazos roboticos con retardos de actuacion: en escenarios con retardo de 2 pasos (`PushCube`), el adaptador mantiene el 93,3 % de exito, igual que el modelo congelado, lo que permite usar PAIRS como capa de seguridad.
- Investigacion en adaptacion en tiempo de test: el repositorio proporciona 3 semillas por tarea con informes de ajuste y evaluacion cerrada, lo que facilita la reproducibilidad de experimentos de test-time adaptation en control.
- Benchmarking de world models: PAIRS actua como referencia para medir la robustez de un world model ante desplazamientos de dinamica, comparando el rendimiento congelado frente al adaptado en las 8 tareas.
- Pipelines de robotica con verificacion de integridad: las sumas SHA256 y los checkpoints por semilla permiten auditar que el adaptador desplegado corresponde al artefacto validado.

## Benchmarks y rendimiento

Resultados de evaluacion en bucle cerrado (media de 3 semillas) segun la model card:

| Tarea | Desplazamiento de dinamica | Congelado / LE-WM (%) | PAIRS con desplazamiento (%) | PAIRS nominal (%) | AUROC de compuerta |
|---|---|---|---|---|---|
| `pusht` | atenuacion 0,5x | 10,0 | 66,7 ± 5,0 | 69,3 ± 0,9 | 0,962 |
| `PushCube` | retardo de 2 pasos | 93,3 | 93,3 ± 0,0 | 93,3 ± 0,0 | 0,491 (abstiene) |
| `Door` | rotacion de 42 grados | 90,0 | 90,0 ± 0,0 | 85,0 ± 0,0 | 0,273 (abstiene) |
| `drawer-open-v2` | rotacion de 30 grados | 15,0 | 80,0 ± 10,8 | 63,3 ± 4,7 | 0,875 |
| `button-press-v2` | rotacion de 30 grados | 0,0 | 56,7 ± 2,4 | 95,0 ± 0,0 | 0,953 |
| `reacher` | atenuacion 0,5x | 26,7 | 32,2 ± 7,8 | 74,4 ± 1,6 | 0,720 |
| `tworoom` | atenuacion 0,5x | 46,7 | 65,6 ± 1,6 | 72,2 ± 1,6 | 0,708 |
| `cube` | atenuacion 0,5x | 66,7 | 72,2 ± 3,1 | 73,3 ± 2,7 | 0,554 |
| **Media 8 tareas** | — | **43,5** | **69,6 (+26,1 pp)** | **78,3 (-0,9 pp)** | — |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio declara 0,0 GB de tamano, lo que sugiere pesos muy ligeros, pero no se especifica el consumo real en memoria.
- GPU recomendadas: no disponible. Al tratarse de adaptadores ligeros sobre world models, es probable que quepan en GPU de consumo, pero no se confirma en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible de forma explicita; el tamano declarado del repo (0,0 GB) lo hace plausible, pero no verificable.
- Opciones de despliegue: carga mediante `huggingface_hub.hf_hub_download` y la funcion `pairs.load_adapter` del paquete `pairs` (repositorio GitHub OpenCausaLab/PAIRS). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PAIRS (este modelo) | Adaptadores de accion sobre world models | no disponible | no aplica | Media 8 tareas: 69,6 % con desplazamiento; 78,3 % nominal | MIT | Hugging Face + GitHub |
| LE-WM (congelado) | World model base | no disponible | no aplica | Media 8 tareas: 43,5 % con desplazamiento | no disponible | Referenciado en la model card |
| Alternativas de test-time adaptation en control continuo | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros adaptadores o metodos de test-time adaptation en control continuo. La unica comparacion directa disponible es contra el world model congelado (LE-WM), que se incluye en la tabla.

## Limitaciones y advertencias

- Modelo especializado en control continuo robotico; no es un modelo de lenguaje y no debe evaluarse con benchmarks de texto.
- La adaptacion no siempre mejora: en `reacher` (32,2 % frente a 26,7 %) y `cube` (72,2 % frente a 66,7 %) la ganancia es modesta, y en `Door` el rendimiento nominal (85,0 %) es inferior al congelado (90,0 %).
- La compuerta de calibracion puede abstenerse correctamente (`PushCube` AUROC 0,491, `Door` AUROC 0,273), pero en `cube` (0,554) la fiabilidad es baja y la adaptacion podria aplicarse de forma poco fiable.
- Dependencia del world model base: los adaptadores estan entrenados para un world model concreto (LE-WM); su transferencia a otros world models no esta documentada.
- Cobertura limitada a 8 benchmarks y 3 semillas; no hay evidencia de generalizacion a tareas fuera de ese conjunto.
- Riesgo de sobreajuste al tipo de desplazamiento evaluado (atenuacion, retardo, rotacion); otros tipos de cambio de dinamica no estan cubiertos.
- Licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento ni sobre el world model base, cuya licencia no se detalla.
- No se documentan sesgos, ya que no es un modelo linguistico; el riesgo principal es el fallo silencioso en entornos con dinamica no representada.
- El repositorio declara 0 descargas y 2 likes en el momento de la consulta, lo que indica baja validacion externa todavia.

## Enlaces

- Hugging Face: https://huggingface.co/OpenCausaLab/PAIRS
- Repositorio GitHub: https://github.com/OpenCausaLab/PAIRS
- Checkpoints e informes por semilla: `checkpoints/CHECKPOINTS.md` dentro del repositorio de Hugging Face
- Citacion (BibTeX): xu2026pairs, "PAIRS: Causal Adaptation of World Model Agents through Test-time Paired Action Attribution", Xu, Yu, Peng, Shang, Liu, Gong y Lu, 2026.
