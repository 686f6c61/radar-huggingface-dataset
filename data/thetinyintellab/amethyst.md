# TheTinyIntelLab/amethyst

## Resumen

Amethyst es una herramienta de predicción de enlaces (link prediction) para grafos desarrollada por The Tiny Intelligence Lab y publicada en Hugging Face bajo el identificador `TheTinyIntelLab/amethyst`. No es un modelo de lenguaje ni una red neuronal entrenada: se trata de un scorer de grafos con cero parámetros aprendidos que construye su índice a partir de las aristas que recibe y ordena enlaces candidatos ausentes combinando votos ponderados por similitud entre vecinos.

El repositorio no contiene un checkpoint, sino la rueda Python v1 (`amethyst-1.0.0-py3-none-any.whl`) y un ejemplo ejecutable en CPU. Acepta grafos no dirigidos, bipartitos, multiplex y tipados, y en los presets soportados ofrece una función `explain` que enumera los votos concretos detrás de cada puntuación, lo que lo hace relevante para investigación en interpretabilidad de knowledge graphs.

Su relevancia actual reside en que compite con baselines clásicos de resource allocation y Adamic–Adar con una fracción de la complejidad de los modelos entrenados, si bien los modelos con entrenamiento puntúan más alto en los leaderboards públicos de OGB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Scorer de grafos basado en votación ponderada por similitud de vecinos (sin red neuronal) |
| Parametros totales | 0 (sin parametros aprendidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada en forma de pares de IDs de nodo) |
| Tipos de cuantizacion | no disponible (no aplica; no hay pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Ninguno: distribucion como rueda Python (`amethyst-1.0.0-py3-none-any.whl`); indice construido en tiempo de ejecucion desde las aristas |

## Arquitectura y entrenamiento

Amethyst no entrena parámetros. Para cada nodo calcula los nodos con vecinos más similares y permite que estos voten con los enlaces que ya poseen, aplicando un peso mayor a las coincidencias más cercanas. El autor lo describe explícitamente como votación ponderada por similitud estándar y no reclama la técnica como novedad. La entrada son pares de IDs de nodo enteros; la salida es una lista ordenada de enlaces ausentes del grafo.

El paquete se distribuye desde la release v1.0.0 del repositorio de GitHub, con la rueda idéntica byte a byte y trazabilidad registrada en `provenance.json` y `SHA256SUMS.txt`. No hay datos de entrenamiento ni proceso de RLHF/DPO; la evaluación compara en los mismos splits frente a resource allocation en BioKG y Adamic–Adar en el resto de conjuntos.

## Capacidades

- Predicción de enlaces en grafos no dirigidos, bipartitos, multiplex y tipados.
- Ordenación de enlaces candidatos ausentes con puntuaciones numéricas.
- Explicabilidad mediante `explain` en los presets soportados, listando los votos que sustentan cada puntuación.
- Presets específicos para datasets OGB como `amethyst-ddi`, `default` y `typed-kg`.
- Ejecución en CPU sin dependencias de GPU.
- No dispone de generación de texto, visión, audio, tool calling, capacidades agénticas ni multilingües.

## Casos de uso

- Predicción de interacciones fármaco-fármaco en investigación biomédica: con el preset `amethyst-ddi` sobre OGB DDI obtiene Hits@20 de 0,688 frente a 0,186 del baseline, útil para priorizar pares candidatos en estudios exploratorios.
- Descubrimiento de enlaces en knowledge graphs tipados: el preset `typed-kg` sobre OGB BioKG alcanza MRR de 0,804 frente a 0,683, adecuado para completar grafos de conocimiento en fase de curación.
- Análisis de redes de interacción de proteínas: sobre HuRI, con cinco splits, obtiene AUROC de 0,889 frente a 0,771, aplicable a la priorización de interacciones no observadas.
- Análisis de reacciones adversas a medicamentos: sobre TWOSIDES alcanza AUROC de 0,961 frente a 0,917, útil para señalar combinaciones potencialmente problemáticas en estudios retrospectivos.
- Investigación en interpretabilidad de grafos: la función `explain` devuelve los votos de vecinos concretos, lo que permite auditar por qué un enlace se puntúa alto en trabajos académicos.
- Experimentación docente y prototipado rápido en CPU: al no requerir pesos ni GPU, el ejemplo de la rueda se ejecuta con `uv` en cualquier máquina para ilustrar predicción de enlaces.

## Benchmarks y rendimiento

| Dataset | Preset | Metric | Amethyst v1 | Baseline |
|---|---|---|---:|---:|
| OGB DDI | `amethyst-ddi` | Hits@20 | 0,688 | 0,186 |
| OGB DDI | `default` | Hits@20 | 0,573 | 0,186 |
| OGB BioKG | `typed-kg` | MRR | 0,804 | 0,683 |
| HuRI, cinco splits | `default` | AUROC | 0,889 | 0,771 |
| TWOSIDES, cinco splits | `default` | AUROC | 0,961 | 0,917 |

El baseline es resource allocation en BioKG y Adamic–Adar en el resto. El autor advierte de que los modelos entrenados puntúan más alto en los leaderboards públicos: HyperFusion reporta 0,9972 en DDI y RelEns 0,9618 en BioKG, cifras copiadas sin volver a ejecutar esos modelos.

## Requisitos de hardware

- VRAM para inferencia: 0 GB; la rueda Python se ejecuta en CPU.
- GPU recomendadas: no aplica; no hay requisitos de GPU documentados.
- Cabe en cualquier equipo con Python 3.13 (el flujo `uv` del ejemplo fija esa versión) y sin GPU dedicada.
- Opciones de despliegue: ejecución directa del paquete Python desde la rueda; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible; no se han publicado mediciones en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amethyst v1 | Scorer de grafos sin entrenamiento | 0 | Hits@20 0,688 en OGB DDI; MRR 0,804 en BioKG | Apache 2.0 | Rueda Python en Hugging Face y GitHub |
| HyperFusion | Modelo entrenado (cita del autor, sin detalles) | no disponible | 0,9972 en DDI (cifra copiada del autor) | no disponible | Leaderboard publico referenciado |
| RelEns | Modelo entrenado (cita del autor, sin detalles) | no disponible | 0,9618 en BioKG (cifra copiada del autor) | no disponible | Leaderboard publico referenciado |
| Resource allocation / Adamic–Adar | Heurísticas clásicas | 0 | 0,186 en DDI; 0,683 en BioKG | no disponible | Implementaciones estándar de grafos |

## Limitaciones y advertencias

- Las puntuaciones ordenan enlaces y pueden superar 1; no deben interpretarse como probabilidades.
- Un nodo sin enlaces no proporciona información al scorer.
- En el año de test de OGB Collab, el preset `default` obtuvo Hits@50 de 0,620 frente a 0,631 de Adamic–Adar.
- En DisGeNET, Amethyst perdió frente a Adamic–Adar cuando los candidatos se ordenaban por separado para cada consulta.
- Se reutilizaron conjuntos de test públicos durante el desarrollo, por lo que los resultados no son pruebas ciegas.
- Es software de investigación; el autor desaconseja su uso para decisiones clínicas o regulatorias.
- El repositorio de Hugging Face no contiene datos de benchmarks y cada dataset tiene sus propios términos.
- El paquete no incluye modelo de lenguaje ni capacidades multilingües; no aplica a tareas de NLP.
- No se documentan sesgos ni riesgos de alucinación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/TheTinyIntelLab/amethyst
- Repositorio de GitHub: https://github.com/TheTinyIntelLab/amethyst
- Release v1.0.0: https://github.com/TheTinyIntelLab/amethyst/releases/tag/v1.0.0
- Preprint de investigación: https://github.com/TheTinyIntelLab/amethyst/blob/main/paper/main.pdf
- Informe de benchmarks: https://github.com/TheTinyIntelLab/amethyst/blob/main/docs/benchmarks.md
- Sitio del laboratorio: https://thetinyintelligencelab.vercel.app/
- Memoria de procedencia: https://huggingface.co/TheTinyIntelLab/amethyst/blob/main/provenance.json
- Hashes de la release: https://huggingface.co/TheTinyIntelLab/amethyst/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/TheTinyIntelLab/amethyst/blob/main/LICENSE
- Cita: https://huggingface.co/TheTinyIntelLab/amethyst/blob/main/CITATION.cff
- Paper de OGB citado: https://arxiv.org/abs/2005.00687
