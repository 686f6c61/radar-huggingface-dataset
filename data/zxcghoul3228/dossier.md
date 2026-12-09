# zxcghoul3228/DOSSIER

## Resumen

DOSSIER (Density of States from Stoichiometry with Encoder Representations) es un modelo de clasificación de texto publicado por el usuario zxcghoul3228 en Hugging Face que predice la densidad de estados electrónica (DOS) de un material a partir únicamente de su fórmula química estequiométrica, sin necesidad de conocer la estructura cristalina. El modelo combina un encoder ModernBERT, preentrenado mediante destilación a partir de un potencial interatómico universal de aprendizaje automático, con una cabeza decodificadora de convolución transpuesta que proyecta la representación latente sobre una rejilla energética de 401 puntos entre −10 y +10 eV respecto al nivel de Fermi.

La relevancia del modelo reside en que evita el cuello de botella computacional de los cálculos DFT (teoría del funcional de la densidad) para obtener la DOS, permitiendo un cribado rápido de composiciones químicas en fases tempranas del descubrimiento de materiales. La salida se expresa en estados eV⁻¹ átomo⁻¹. El repositorio ocupa 3,2 GB y contiene los pesos en formato PyTorch (`dos_model.pth`) junto con la configuración y el tokenizador de ModernBERT.

Se trata de un modelo de nicho con 28 descargas y ningún "like" en el momento de la consulta, lo que sugiere un uso limitado a investigación especializada. No se dispone de información sobre el número de parámetros, la longitud de contexto ni los idiomas soportados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT + cabeza decodificadora de convolución transpuesta |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`dos_model.pth`), más `config.json` y tokenizador |
| Tarea | Predicción de densidad de estados electrónica a partir de fórmula química |
| Rejilla de salida | 401 puntos, de −10 a +10 eV respecto al nivel de Fermi |
| Unidades de salida | estados eV⁻¹ átomo⁻¹ |
| Tamaño del repositorio | 3,2 GB |

## Arquitectura y entrenamiento

La arquitectura sigue un esquema encoder-decoder asimétrico. El encoder es un ModernBERT, un transformer bidireccional de la familia BERT con atención eficiente y contexto largo, que en este caso fue preentrenado mediante destilación a partir de un potencial interatómico universal de aprendizaje automático (la model card no especifica cuál). El texto de entrada es la fórmula química estequiométrica, tokenizada con el tokenizador de ModernBERT. La representación resultante se pasa a una cabeza de convolución transpuesta que genera la curva DOS completa sobre la rejilla de 401 puntos energéticos.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo de regresión científica). Tampoco se especifica el tamaño del encoder ModernBERT empleado (base o large). La innovación principal es el enfoque structure-free: predecir propiedades electrónicas sin geometría cristalina, lo que reduce drásticamente el coste frente a DFT.

## Capacidades

- Predicción de la densidad de estados electrónica (DOS) a partir de una fórmula química estequiométrica, sin estructura cristalina.
- Salida en una rejilla fija de 401 puntos entre −10 y +10 eV respecto al nivel de Fermi.
- Unidades físicas consistentes en estados eV⁻¹ átomo⁻¹.
- Codificación de composiciones químicas mediante tokenizador ModernBERT.
- Compatible con la librería `transformers` y con `text-embeddings-inference` / endpoints compatibles (según los tags del repositorio).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking".
- Capacidades multilingües: no disponibles; el dominio de entrada son fórmulas químicas, no lenguaje natural.

## Casos de uso

- Cribado de composiciones en descubrimiento de materiales: dado un conjunto de fórmulas candidatas, el modelo genera rápidamente una estimación de la DOS para priorizar cuáles pasar a cálculos DFT más costosos, reduciendo el número de simulaciones necesarias.
- Estimación de metalicidad o carácter aislante: a partir de la DOS predicha se puede inferir si un compuesto presenta estados en el nivel de Fermi, útil como filtro temprano en la búsqueda de conductores o semiconductores.
- Generación de descriptores electrónicos para modelos aguas abajo: la curva DOS de 401 puntos puede usarse como feature vector en modelos de predicción de propiedades (band gap, conductividad térmica, estabilidad) sin ejecutar DFT.
- Enriquecimiento de bases de datos de materiales: completar registros de composiciones conocidas con una DOS aproximada cuando no existe estructura cristalina resuelta, como en Materials Project o bases similares.
- Docencia e investigación en ciencia de materiales computacional: emplear el modelo como aproximación rápida para ilustrar tendencias electrónicas a lo largo de una serie de composiciones.
- Integración en pipelines de alto rendimiento: al ser un modelo de encoder ligero respecto a DFT, puede desplegarse en un endpoint compatible con `text-embeddings-inference` para servir predicciones por lotes de fórmulas en un servicio interno.
- Exploración de aleaciones y compuestos dopados: evaluar cómo varía la DOS al modificar la estequiometría de un sistema conocido, como paso previo a un estudio estructural detallado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio pesa 3,2 GB, lo que sugiere un modelo de tamaño moderado; la VRAM necesaria para inferencia no está documentada.
- Al ser un encoder tipo BERT con una cabeza convolucional, es probable que quepa en GPU de consumo (RTX 3060, 4060, 4090), pero este dato no está confirmado en la información disponible.
- GPU recomendadas: no disponible. Por tamaño de repositorio, una GPU con al menos 8 GB de VRAM sería un punto de partida razonable, sujeto a verificación.
- Opciones de despliegue: `transformers` (carga mediante `AutoModel.from_config` más la cabeza deconvolucional y `load_state_dict` desde `dos_model.pth`); los tags indican compatibilidad con `text-embeddings-inference` y endpoints compatibles. No se menciona soporte de GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La tarea (predicción de DOS a partir de fórmula química sin estructura) es específica y no se identifican alternativas en los datos disponibles.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DOSSIER | no disponible | no disponible | DOS desde fórmula química | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo predice la DOS únicamente a partir de la estequiometría; no distingue entre polimorfos con la misma fórmula, lo que puede producir predicciones idénticas para estructuras cristalinas con propiedades electrónicas muy distintas.
- La rejilla de salida está fijada entre −10 y +10 eV respecto al nivel de Fermi; estados fuera de ese rango no se representan.
- No se documentan sesgos, pero al ser un modelo entrenado sobre una distribución concreta de materiales, es probable que generalice peor en composiciones alejadas de los datos de entrenamiento (elementos poco frecuentes, sistemas fuertemente correlacionados, materiales magnéticos).
- Riesgo de alucinación en sentido estadístico: la salida es una predicción continua que puede ser plausible pero físicamente incorrecta; no debe usarse como sustituto de DFT en decisiones críticas sin validación.
- No se especifican los idiomas soportados ni la longitud de contexto; el uso previsto es con fórmulas químicas, no con texto libre.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre la exactitud científica de las predicciones.
- Documentación muy escasa: no hay información sobre parámetros, datos de entrenamiento ni evaluación, lo que dificulta la reproducibilidad.
- El repositorio tiene muy poca tracción (28 descargas, 0 likes), por lo que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zxcghoul3228/DOSSIER
- Demo Space: https://huggingface.co/spaces/zxcghoul3228/DOSSIER_demo
- No se han encontrado otros enlaces (papers, blogs, repositorios) en la información disponible.
