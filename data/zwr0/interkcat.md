# zwr0/Interkcat

## Resumen

Interkcat es un modelo de regresión multimodal desarrollado por el usuario zwr0 que predice parámetros cinéticos enzimáticos a partir de la secuencia de aminoácidos de una enzima y la cadena SMILES de un sustrato, sin requerir estructura 3D. El modelo combina un codificador de proteínas ESM-2 (150M parámetros, de Meta) con una red de atención sobre grafos moleculares de tres capas y un mecanismo de atención cruzada bidireccional entre residuos y átomos. La salida es una predicción en escala logarítmica (log₁₀) del número de recambio (*k*<sub>cat</sub>), y el release incluye modelos separados para la constante de Michaelis (*K*<sub>m</sub>) y la eficiencia catalítica (*k*<sub>cat</sub>/*K*<sub>m</sub>).

El modelo se entrenó sobre el conjunto de datos EITLEM-Kinetics (Shen et al., *Chem Catalysis* 4, 101094, 2024) con hasta 200 épocas y parada temprana tras 20 épocas sin mejora en R² de validación. El repositorio contiene 15 checkpoints de PyTorch (cinco ejecuciones por tarea) y ocupa 9,0 GB. Es relevante porque ofrece una alternativa sin estructura 3D a los métodos tradicionales de predicción de cinética enzimática, con métricas publicadas por tarea y por similitud de secuencia/sustrato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-2 (codificador de proteínas) + GAT de 3 capas (grafos moleculares) + atención cruzada bidireccional + cabeza de regresión |
| Parametros totales | No disponible (el checkpoint pesa ~600 MB; ESM-2 base tiene 150M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitada por la longitud máxima de ESM-2, no especificada en la información) |
| Tipos de cuantizacion | No disponible (checkpoints en PyTorch `state_dict` de precisión completa) |
| Idiomas soportados | No aplica (entrada: secuencia de aminoácidos y SMILES) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`.pth`) |

## Arquitectura y entrenamiento

Interkcat emplea un codificador ESM-2 (`facebook/esm2_t30_150M_UR50D`) para representar cada residuo de la secuencia proteica y una red de atención sobre grafos (GAT) de tres capas para codificar átomos y enlaces del sustrato a partir de su SMILES. Sobre ambas representaciones se aplica atención cruzada bidireccional: cada residuo atiende a los átomos y cada átomo atiende a los residuos. Un pooling enmascarado y una cabeza de regresión combinan las representaciones para predecir log₁₀(*k*<sub>cat</sub>). El modelo admite `return_attn=True` para devolver las matrices de atención, lo que permite inspeccionar qué residuos se asocian con el sustrato.

El entrenamiento se realizó sobre EITLEM-Kinetics con hasta 200 épocas y parada temprana tras 20 épocas sin mejora en R² de validación. Cada tarea (KCAT, KM, KKM) usó cinco particiones aleatorias 80/10/10 independientes. Los registros disponibles son 34.140 para KCAT, 28.294 para KM y 13.262 para KKM. No se especifica en la información proporcionada si hubo RLHF, DPO u otras técnicas de ajuste fino, ni el número total de tokens o composición detallada del dataset más allá de la fuente citada.

## Capacidades

- Predicción de número de recambio (*k*<sub>cat</sub>) a partir de secuencia de aminoácidos y SMILES del sustrato.
- Predicción de constante de Michaelis (*K*<sub>m</sub>) mediante modelo separado.
- Predicción de eficiencia catalítica (*k*<sub>cat</sub>/*K*<sub>m</sub>) mediante modelo separado.
- Predicción en escala log₁₀ (conversión a unidades originales mediante `10 ** y`).
- Inspección de atención residuo-átomo mediante `return_attn=True`, útil para interpretabilidad.
- No requiere estructura 3D de la enzima.
- No se documentan capacidades de generación de texto, tool calling, agentes, multilingüismo ni visión: es un modelo especializado de regresión.

## Casos de uso

- **Cribado de enzimas para biocatálisis**: dado un conjunto de secuencias candidatas y un sustrato de interés, Interkcat permite priorizar enzimas con mayor *k*<sub>cat</sub> predicho sin necesidad de resolver estructuras cristalográficas, reduciendo el número de ensayos experimentales.
- **Diseño de mutantes enzimáticos**: al evaluar variantes de una enzima frente al mismo sustrato, el modelo estima el impacto de cada mutación en la actividad catalítica, orientando campañas de ingeniería de proteínas.
- **Predicción de especificidad de sustrato**: combinando el modelo con distintos SMILES para una misma enzima, se puede estimar qué sustratos tienen mayor eficiencia catalítica predicha (*k*<sub>cat</sub>/*K*<sub>m</sub>) y priorizar experimentos.
- **Anotación funcional de genomas**: para enzimas putativas sin caracterizar, el modelo asigna una estimación cuantitativa de actividad frente a sustratos conocidos, complementando anotaciones basadas en homología.
- **Interpretabilidad estructural**: usando `return_attn=True`, los investigadores pueden identificar residuos con alta atención al sustrato y contrastarlos con estructuras experimentales, como se muestra en la model card con IDH (PDB 4AJ3) e inosina/NADP+.
- **Integración en pipelines de química computacional**: el modelo se carga como módulo PyTorch y acepta listas de pares secuencia-SMILES, por lo que puede嵌入 en flujos automatizados de evaluación de bibliotecas enzimáticas.

## Benchmarks y rendimiento

Resultados de test publicados en la model card (media ± desviación estándar sobre cinco particiones aleatorias; RMSE y MAE en unidades log₁₀):

| Tarea | Registros train/val/test | R² | Pearson *r* | RMSE | MAE |
|---|---:|---:|---:|---:|---:|
| KCAT | 27.312 / 3.414 / 3.414 | 0,677 ± 0,012 | 0,827 ± 0,007 | 0,861 ± 0,022 | 0,579 ± 0,021 |
| KM | 22.635 / 2.829 / 2.830 | 0,634 ± 0,007 | 0,799 ± 0,005 | 0,784 ± 0,007 | 0,570 ± 0,008 |
| KKM | 10.609 / 1.326 / 1.327 | 0,570 ± 0,010 | 0,765 ± 0,005 | 1,179 ± 0,013 | 0,828 ± 0,021 |

Análisis por similitud de secuencia (KCAT, semilla 1234, R² = 0,701): de 3.414 registros de test, 3.170 tenían al menos 80% de identidad de secuencia con una secuencia de entrenamiento, con R² = 0,736 en ese grupo; por debajo del 60% de identidad (*n* = 189), el R² cayó a 0,284.

No se han publicado resultados de benchmarks en la información disponible para comparar con modelos de la misma categoría.

## Requisitos de hardware

- **VRAM estimada para inferencia**: cada checkpoint pesa ~600 MB; con ESM-2 150M y el GAT, la inferencia en FP32 requiere aproximadamente 2-4 GB de VRAM, dependiendo del tamaño del lote y la longitud de las secuencias.
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4). Para lotes grandes, A100 o H100 no son necesarias pero aceleran el procesamiento.
- **Consumer GPU**: sí, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores; también puede ejecutarse en CPU (el código de ejemplo selecciona CUDA si está disponible).
- **Opciones de despliegue**: carga directa con PyTorch (`torch.load` + `load_state_dict`); requiere PyTorch, PyTorch Geometric, Transformers, RDKit, NumPy y pandas. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de regresión).
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Interkcat es un modelo especializado de regresión enzimática; no se han publicado en la model card comparativas con alternativas como UniKP, DLKcat u otros predictores de *k*<sub>cat</sub>, por lo que no se puede establecer una comparativa cuantitativa sin inventar datos.

| Modelo | Parametros | Contexto | R² KCAT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Interkcat | No disponible (~150M base ESM-2) | No disponible | 0,677 ± 0,012 | MIT | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Dependencia de similitud**: el rendimiento cae notablemente en secuencias con baja identidad al conjunto de entrenamiento (R² = 0,284 por debajo del 60% de identidad frente a 0,736 por encima del 80%). Las predicciones para enzimas novedosas deben interpretarse con cautela.
- **Sesgo del dataset**: entrenado exclusivamente sobre EITLEM-Kinetics; la generalización a familias enzimáticas o condiciones experimentales poco representadas en ese conjunto no está garantizada.
- **Alucinación / error de predicción**: RMSE de 0,861 en log₁₀ para KCAT implica errores típicos de casi un orden de magnitud en *k*<sub>cat</sub>; no debe usarse como sustituto de mediciones experimentales en decisiones críticas.
- **Sin estructura 3D**: el modelo no incorpora información estructural; pares enzima-sustrato cuyo comportamiento dependa de conformación o cofactores no modelados pueden predecirse con menor precisión.
- **Requisitos de dependencias**: necesita PyTorch Geometric, RDKit y el código fuente personalizado (`model.py` del repositorio de GitHub); no es un modelo cargable directamente con `AutoModel`.
- **Licencia MIT**: permite uso comercial y modificación, pero el modelo base ESM-2 tiene su propia licencia (MIT según la información de Hugging Face) que debe respetarse.
- **Idiomas**: no aplica; las entradas son secuencias de aminoácidos y SMILES, no texto natural.

## Enlaces

- Hugging Face: https://huggingface.co/zwr0/Interkcat
- Pesos y métricas KCAT: https://huggingface.co/zwr0/Interkcat/tree/main/KCAT
- Release completo: https://huggingface.co/zwr0/Interkcat/tree/4e351d4337fbf974b39915cd4edfa00441b65f96
- Código fuente: https://github.com/ZWR0/Interkcat
- `model.py`: https://github.com/ZWR0/Interkcat/blob/4a1ed1d7087407906618c38d0c937b8cf6cd64ce/Codes/model.py
- Modelo base ESM-2: https://huggingface.co/facebook/esm2_t30_150M_UR50D
- Dataset de referencia: Shen et al., *Chem Catalysis* 4, 101094, 2024 (EITLEM-Kinetics)
