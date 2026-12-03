# udgamlabs/biocell

## Resumen

BioCell es un modelo de 16,3 millones de parámetros desarrollado por Udgam Labs que predice cómo cambia la expresión génica de células humanas cuando se activan o desactivan uno o dos genes mediante CRISPRi (apagado) o CRISPRa (encendido). Dado un tipo celular y un gen, devuelve el cambio predicho en la actividad de 3.000 genes, funcionando como un "simulador de célula virtual" para priorizar hipótesis antes de invertir tiempo de laboratorio.

El modelo se enmarca en la categoría de modelos de predicción de perturbaciones genéticas de célula única, un área donde Arc Institute mantiene un evaluador de referencia (Virtual Cell Challenge, cell-eval 0.8.2). BioCell cubre cinco líneas celulares humanas (K562, RPE1, Jurkat, H1 y HepG2) y compite directamente con modelos publicados como Scouter, además de con baselines simples tipo KG-kNN.

Su relevancia actual radica en que ofrece pesos abiertos bajo licencia Apache 2.0, inferencia en CPU de portátil (20-40 ms por predicción, unos 1 segundo al cargar las tres copias), y un paquete de inferencia autocontenido con scripts `predict.py` y `models.py`. No obstante, el propio autor documenta que el modelo alcanza solo entre el 24% y el 49% del techo experimental y que rinde por debajo de su versión v2.0 en tres de las cinco líneas celulares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo biológico de predicción de expresión génica; pesos en tensores planos) |
| Parametros totales | 16,3 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: línea celular + lista de genes) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión nativa) |
| Idiomas soportados | no aplica (modelo biológico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model_seed0..2.safetensors`, tensores planos sin código serializado) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que es un modelo de 16,3 M de parámetros con pesos almacenados como tensores planos en tres ficheros safetensors (`model_seed0..2.safetensors`), correspondientes a tres copias del modelo que se promedian en inferencia. El repositorio incluye además `config.json`, `inference_pack.npz` y `bio_atlas.json.gz`, que contienen todo lo necesario para la inferencia sin dependencias externas de datos.

El entrenamiento se realizó sobre datos de perturbaciones CRISPR de célula única, con genes de test excluidos del conjunto de entrenamiento salvo dos excepciones documentadas: STIL y PTPN1, que estuvieron presentes en entrenamiento como genes activados individuales procedentes de los datos de Norman 2019. El modelo predice sobre un panel fijo de 3.000 genes (no los ~20.000 del genoma completo) y solo contempla interruptores génicos, sin fármacos ni dosis. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Predicción de cambios de expresión génica al apagar (CRISPRi, `modality="knockdown"`) o encender (CRISPRa, `modality="activate"`) un gen en cinco líneas celulares humanas: K562 (leucemia), RPE1 (retina), Jurkat (célula T), H1 (célula madre) y HepG2 (hígado).
- Predicción de perturbaciones dobles (dos genes a la vez) con descomposición de sinergia: compara el efecto combinado predicho con la suma de los efectos individuales.
- Salida de 3.000 genes con delta de cambio por gen (`out["delta_all"]`), ordenados según `vc.hvg_syms`.
- Puntuación de familiaridad (`confidence.tier`: High, Medium o Low) que indica cuán cerca están el gen y el tipo celular de lo visto en entrenamiento.
- Soporte para células control propias del usuario (`perturb_custom_cells`): acepta un array NumPy con una fila por célula no perturbada y detección automática de conteos crudos, convirtiéndolos a log1p por 10.000. Requiere al menos 50 símbolos génicos coincidentes con los 3.000 del modelo.
- Interfaz de línea de comandos (`predict.py`) que imprime el resultado completo en JSON.
- Inferencia en CPU sin GPU, con latencia de 20-40 ms por predicción y ~1 segundo de carga de las tres copias.

## Casos de uso

- Priorización de experimentos CRISPR: dado un gen candidato y una línea celular, el modelo devuelve los genes que predice al alza o a la baja, permitiendo descartar hipótesis antes de gastar tiempo y coste de laboratorio. La puntuación de familiaridad ayuda a juzgar si la predicción es extrapolable.
- Diseño de cribados de perturbación doble: la función de sinergia compara el efecto combinado de dos genes con la suma de efectos individuales, útil para identificar interacciones genéticas no aditivas antes de validarlas experimentalmente.
- Análisis de datos de célula única propios: con `perturb_custom_cells`, un laboratorio puede cargar sus células control y obtener predicciones sobre su propio contexto biológico (con la advertencia de que estas predicciones no están puntuadas en los resultados del autor).
- Docencia y formación en biología computacional: el modelo se ejecuta en CPU de portátil en menos de un segundo, lo que permite demostraciones interactivas de predicción de perturbaciones sin infraestructura especializada.
- Integración en pipelines bioinformáticos: los scripts `predict.py` y `models.py` y la salida JSON facilitan su incorporación en flujos automatizados de análisis de expresión génica.
- Exploración de mecanismos en líneas celulares de referencia: comparar predicciones entre K562, RPE1, Jurkat, H1 y HepG2 para un mismo gen permite estudiar especificidad de contexto celular de forma computacional.
- Filtrado previo en estudios de medicina de precisión (solo investigación): identificar genes cuya modulación predice cambios en programas de expresión relevantes, siempre como herramienta de investigación y nunca como base para diagnóstico o tratamiento.

## Benchmarks y rendimiento

Evaluados con el evaluador Virtual Cell Challenge de Arc Institute (cell-eval 0.8.2, perfil vcc), genes de test fuera de entrenamiento, tres copias del modelo promediadas:

| Línea celular (genes de test) | DES | PDS | % del techo | Baseline KG-kNN % |
|---|---|---|---|---|
| K562, leucemia (311) | 0,110 | 0,738 | 39,7 | 26,6 |
| RPE1, retina (340) | 0,267 | 0,731 | 48,7 | 33,7 |
| Jurkat, célula T (351) | 0,108 | 0,698 | 36,4 | 23,7 |
| H1, célula madre (22) | 0,102 | 0,688 | 27,6 | 24,7 |
| HepG2, hígado, nunca entrenado (327) | 0,097 | 0,609 | 24,4 | 15,0 |

DES mide la capacidad de identificar qué genes cambian; PDS mide la capacidad de distinguir una perturbación de otra (0,5 es azar); el techo es lo que puntúa repetir el propio experimento de laboratorio.

Comparación con Scouter (sin intervalo de confianza): PDS de 0,738 frente a 0,679 en K562, y 0,731 frente a 0,691 en RPE1. En DES están igualados (0,110 frente a 0,112 en K562). Frente al baseline KG-kNN, BioCell supera el PDS en cuatro líneas (K562 +0,093, intervalo +0,071 a +0,115) y empata en células madre.

## Requisitos de hardware

- Inferencia en CPU: el autor probó el modelo en un entorno limpio de Python 3.11 solo con CPU, sin GPU, cargando las tres copias en aproximadamente 1 segundo y con 20-40 ms por predicción.
- VRAM estimada: no aplica para el flujo probado (CPU); el tamaño del repositorio es de 0,2 GB, por lo que los pesos caben holgadamente en memoria de cualquier equipo convencional.
- GPU recomendadas: no se especifican; no son necesarias para el uso documentado.
- Cabe en GPU de consumo: sí, aunque el flujo de referencia es CPU.
- Opciones de despliegue: scripts propios `predict.py` y `models.py` incluidos en el repositorio, con dependencias mínimas (`torch`, `numpy`, `safetensors`, `huggingface_hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: ~20-40 ms por predicción en CPU de portátil; ~1 s de carga de las tres copias.

## Comparativa con modelos similares

| Modelo | Parámetros | Líneas celulares | PDS K562 | PDS RPE1 | DES K562 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| BioCell | 16,3 M | 5 | 0,738 | 0,731 | 0,110 | Apache 2.0 | Pesos abiertos en HF |
| Scouter | no disponible | no disponible | 0,679 | 0,691 | 0,112 | no disponible | Publicado |
| KG-kNN (baseline) | no aplica | según datos | ~26,6% del techo | ~33,7% del techo | no disponible | no disponible | Baseline de referencia |
| BioCell v2.0 (versión previa del autor) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | Referenciado en la model card |

BioCell supera a Scouter en PDS en K562 y RPE1, empata en DES en K562, y supera al baseline KG-kNN en PDS en cuatro de cinco líneas. Sin embargo, rinde por debajo de su propia versión v2.0 en tres líneas (K562 39,7 frente a 41,3; RPE1 48,7 frente a 51,2; Jurkat 36,4 frente a 38,7, en porcentaje del techo).

## Limitaciones y advertencias

- Lejos del techo experimental: alcanza solo entre el 24% y el 49% de lo que puntúa repetir el experimento de laboratorio.
- Línea hepática (HepG2): su error medio absoluto (MAE) es 0,0833 frente a 0,0704-0,0729 de los baselines simples; una sola copia del modelo rinde peor que tres en esta línea (19,1% frente a 24,4%).
- Células madre (H1): solo 22 genes de test; empata con el baseline en DES y PDS, y empeora en MAE (+0,004).
- Inferior a BioCell v2.0 en tres líneas celulares (K562, RPE1, Jurkat).
- La puntuación de familiaridad solo correlaciona con la capacidad de encontrar genes cambiados en las líneas entrenadas, no con PDS en la línea hepática ni en células madre.
- Una comprobación de ajuste en entrenamiento falló (Jurkat, gen MED27, 0,874 frente a un umbral de 0,90).
- Alcance limitado: 3.000 genes (no los ~20.000 del genoma), solo interruptores génicos, sin fármacos ni dosis.
- Las predicciones sobre células propias del usuario no tienen puntuación en los resultados del autor y deben tratarse como no validadas.
- No es consejo médico ni debe usarse para diagnóstico o decisiones de tratamiento.
- No se detallan sesgos conocidos, riesgos de alucinación en sentido lingüístico ni restricciones adicionales de licencia más allá de Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/biocell
- Simulador (Space): https://huggingface.co/spaces/udgamlabs/biocell
- Página del modelo: https://udgamlabs.com/models/biocell
- Informe de investigación: https://udgamlabs.com/research/biocell
- Artículo de blog: https://udgamlabs.com/blog/biocell
- Código en GitHub: https://github.com/udgamlabs/biocell
