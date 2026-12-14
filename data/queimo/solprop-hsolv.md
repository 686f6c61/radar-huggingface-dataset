# Queimo/solprop-hsolv

## Resumen

SolProp solvation enthalpy (Hsolv) es un ensamble de doce redes neuronales de grafos publicado en Hugging Face por el usuario Queimo, que predice la entalpía de solvatación a 298 K (en kcal/mol) de un soluto en un disolvente a partir de sus representaciones SMILES. El modelo no es original de Queimo: los pesos corresponden a los modelos `Hsolv` de SolProp_ML, desarrollados por Vermeire, Chung y Green (MIT) y publicados en el *Journal of the American Chemical Society* en 2022. La contribución del repositorio es puramente de empaquetado: conversión de los checkpoints PyTorch a formato `safetensors`, renombrado de parámetros y verificación de integridad mediante SHA-256.

El problema que resuelve es la estimación rápida de magnitudes termodinámicas de solvatación sin recurrir a simulación molecular costosa, algo relevante en cribado de disolventes, diseño de procesos químicos y formulación. Se trata de un modelo especializado de química computacional, no de un modelo de lenguaje: no procesa texto libre ni mantiene conversaciones, sino pares soluto-disolvente expresados como grafos moleculares.

El interés actual del repositorio es la disponibilidad de los pesos en `safetensors` con procedencia verificable y una implementación de inferencia independiente (`screening-properties`) que reproduce las predicciones del código original con un error máximo de 5e-6 kcal/mol en 75 solutos de referencia en agua. El estado estándar es Ben-Naim (1 mol/L en gas a 1 mol/L en disolución).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamble de 12 redes neuronales de grafos (MPN, message passing neural network) con dos codificadores separados para disolvente y soluto y cabezal feed-forward |
| Parametros totales | No disponible (12 miembros; el tamano por miembro no se detalla en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada: pares de moleculas via SMILES, no secuencias de texto) |
| Tipos de cuantizacion | No disponible; pesos almacenados en float32 |
| Idiomas soportados | No aplica (modelo quimico, no linguistico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`model_0.safetensors` … `model_11.safetensors`) mas `config.json` |
| Libreria | PyTorch |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |
| Salida | Entalpia de solvatacion a 298 K en kcal/mol (media del ensamble) e incertidumbre (desviacion estandar del ensamble) |

## Arquitectura y entrenamiento

Cada miembro del ensamble es una red de paso de mensajes (MPN) sobre grafos moleculares con dos ramas independientes: una procesa el disolvente y otra el soluto. Las representaciones resultantes se concatenan y pasan por un cabezal feed-forward de varias capas que produce la prediccion escalar de entalpia de solvatacion. Los nombres de parametros en el repositorio reflejan esta estructura (`solvent`, `solute`, `ffn.0` … `ffn.6`), resultado del renombrado desde los nombres originales (`mpn_1`, `mpn_2`). Cada miembro tiene su propio escalador de objetivo (media y desviacion estandar en kcal/mol) registrado en `config.json`.

El entrenamiento original se describe en Vermeire, Chung y Green (JACS, 2022) sobre el conjunto SolProp v1.2, que contiene moleculas organicas neutras. La informacion proporcionada no detalla el numero de tokens ni la composicion exacta del dataset, ni si se empleo RLHF o DPO (procedimientos no aplicables a este tipo de modelo). La innovacion tecnica del empaquetado es la conversion con el unpickler weights-only de PyTorch, que evita ejecutar codigo del checkpoint original, la preservacion exacta de los pesos en float32 y la inclusion de hashes SHA-256 por archivo para trazabilidad.

## Capacidades

- Prediccion de entalpia de solvatacion a 298 K (kcal/mol) para pares soluto-disolvente definidos por SMILES.
- Cuantificacion de incertidumbre mediante la desviacion estandar del ensamble de 12 modelos (no calibrada como intervalo de confianza).
- Conversion interna a entalpia de hidratacion en el estado estandar de gas ideal a 1 bar (correccion −RT + αRT², equivalente a −2,29 kJ/mol a 298,15 K).
- Verificacion de integridad de pesos mediante SHA-256 en la carga desde `screening-properties`.
- Reproduccion de las predicciones del codigo upstream de SolProp_ML con error maximo de 5e-6 kcal/mol en el conjunto de referencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo generativo de texto.
- No procesa vision, audio ni modalidades distintas de grafos moleculares.
- Cobertura limitada a moleculas organicas neutras segun los datos de entrenamiento.

## Casos de uso

- Cribado de disolventes en diseno de procesos: estimar la entalpia de solvatacion de un soluto candidato en decenas de disolventes para priorizar experimentos, aprovechando que la inferencia sobre grafos es orders de magnitud mas rapida que la simulacion molecular.
- Formulacion farmaceutica y agroquimica: evaluar la afinidad termodinamica de principios activos en vehiculos acuosos u organicos antes de ensayos de solubilidad, usando la salida de hidratacion cuando el disolvente es agua.
- Priorizacion en quimica verde: comparar disolventes alternativos menos toxicos frente a los convencionales midiendo la penalizacion energetica de solvatacion del soluto de interes.
- Analisis de sensibilidad y propagacion de incertidumbre: emplear la desviacion estandar del ensamble para descartar predicciones poco fiables antes de comprometer recursos experimentales.
- Generacion de descriptores para modelos aguas abajo: usar la entalpia predicha como feature en pipelines de prediccion de solubilidad, coeficientes de particion o energia libre de solvatacion.
- Validacion de infraestructura de quimioinformatica: el conjunto de referencia de 75 solutos en agua con predicciones upstream permite verificar que una instalacion de `screening-properties` reproduce correctamente los resultados.
- Docencia e investigacion en termodinamica computacional: ilustrar la diferencia entre estados estandar Ben-Naim y gas ideal a 1 bar con un modelo reproducible y de licencia abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de validacion es la comparacion con el codigo upstream: la implementacion de `screening-properties` reproduce las predicciones de SolProp_ML para 75 solutos en agua con una discrepancia maxima de 5e-6 kcal/mol. No se proporcionan metricas como MAE o RMSE frente a datos experimentales.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; al tratarse de 12 redes de grafos de tamano moderado en float32, es esperable que quepa holgadamente en GPUs de consumo, pero el repositorio no publica el conteo de parametros ni cifras de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada; cualquier GPU con soporte CUDA para PyTorch deberia ser suficiente, y la CPU es viable para lotes pequenos.
- GPU de consumo: previsiblemente si (RTX 3060 o superior), aunque sin cifras verificadas en la documentacion.
- Opciones de despliegue: la via soportada es la libreria `screening-properties` (PyTorch), que descarga el repositorio en una revision fijada y verifica los hashes. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| SolProp Hsolv (este repositorio) | Ensamble de 12 MPN | Entalpia de solvatacion a 298 K | CC BY 4.0 | Pesos en safetensors en Hugging Face |
| SolProp_ML original (Vermeire et al.) | Ensamble de 12 MPN | Entalpia de solvatacion a 298 K | CC BY 4.0 | Checkpoints PyTorch en Zenodo |
| Otros modelos de solvatacion (p. ej. basados en contribuciones de grupos o COSMO-RS) | Metodos fisico-empiricos | Energia libre o entalpia de solvatacion | Variable | Implementaciones comerciales o academicas |

La informacion proporcionada no incluye comparaciones con modelos alternativos de prediccion de entalpia de solvatacion, por lo que no se dispone de cifras de rendimiento relativo.

## Limitaciones y advertencias

- Sesgos de dominio: el entrenamiento cubre unicamente moleculas organicas neutras; las predicciones para especies ionicas, sales, metales o moleculas muy grandes fuera de la distribucion de entrenamiento no son fiables.
- La incertidumbre reportada es la desviacion estandar del ensamble y no un intervalo de confianza calibrado; no debe interpretarse como cota de error garantizada.
- Riesgo de extrapolacion: SMILES invalidos, tautomeros inusuales o disolventes poco representados en los datos pueden producir predicciones sin sentido fisico.
- La salida corresponde al estado estandar Ben-Naim; usarla como entalpia de hidratacion requiere la correccion documentada (−RT + αRT²), y omitirla introduce un error de aproximadamente 2,29 kJ/mol a 298,15 K.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es obligatorio citar a Vermeire, Chung y Green (JACS, 2022) y conservar el aviso de licencia.
- El repositorio no aporta mejoras cientificas: cualquier cambio en los pesos respecto al original seria un error de conversion, no una mejora; conviene verificar los SHA-256 al desplegar.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni razonamiento conversacional; integrarlo requiere codigo que construya los grafos moleculares.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Queimo/solprop-hsolv
- Codigo original SolProp_ML: https://github.com/fhvermei/SolProp_ML
- Checkpoints y datos originales (Zenodo): https://doi.org/10.5281/zenodo.5970538
- Articulo de referencia: https://doi.org/10.1021/jacs.2c01768 (Vermeire, Chung y Green, *J. Am. Chem. Soc.*, 2022)
