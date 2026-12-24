# unifiedenergy11/SymbioteAI

## Resumen

SymbioteOS v36.0 (SymbioteAI) es un sistema cognitivo experimental publicado por James Jackson (usuario unifiedenergy11) que se presenta como un "sistema operativo cognitivo multi-especie de caja transparente, autónomo y endurecido en seguridad". No es un modelo de lenguaje convencional con pesos abiertos y arquitectura publicada, sino una capa de orquestación que envuelve un núcleo neuronal denominado `Qwen4-35B-A3B-CORTEX-v2` (35B parámetros totales, 3B activos) junto con centinelas de espacio de estados en CPU (`Mamba-370M` y `Mamba-130M`) y decenas de módulos heurísticos denominados "órganos".

El repositorio en Hugging Face ocupa 0,2 GB, lo que es incompatible con un modelo de 35B parámetros en punto flotante completo; todo apunta a que contiene código, artefactos ligeros, recibos de verificación (`.symproof.json`) y pesos de socket o calibración, no los pesos del núcleo neuronal citado. La librería declarada es `symbioteos`, sin pipeline definido y sin ningún dato de descargas.

Su relevancia actual es limitada pero no nula: propone un patrón interesante de auditoría y control de bucle para modelos con modo de razonamiento (límites exactos de presupuesto de tokens de pensamiento, detección de sobreconfianza mediante AUROC fuera de distribución con un Mamba en CPU y verificación conforme de predicciones). Sin embargo, la model card mezcla afirmaciones verificables con referencias a "Papers XIII-XLIII" alojadas en una página personal, sin resultados de benchmarks estándar (MMLU, GSM8K, HumanEval) ni evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema híbrido: núcleo neuronal `Qwen4-35B-A3B-CORTEX-v2` (Mixture of Experts, 35B totales / 3B activos, routing nativo k=8) servido con `llama-server` en C++, más centinelas SSM en CPU (`Mamba-370M`, `Mamba-130M`) y capa de módulos "organos" (Lorentz hyperbolic alignment en H^16, conformal Mondrian, e-detectores Shiryaev-Roberts) |
| Parametros totales | 35B (nucleo citado `Qwen4-35B-A3B-CORTEX-v2`); no disponible para el conjunto del repositorio |
| Parametros activos | 3B (MoE, k=8) |
| Longitud de contexto | 16 384 tokens (`-c 16384`, con `-np 2` y KV cache unificado) |
| Tipos de cuantizacion | KV cache `q8_0`; cuantizaciones de los pesos no disponibles |
| Idiomas soportados | Inglés (`en` segun la metadata del repositorio) |
| Licencia | MIT |
| Formato de pesos | No disponible (repo de 0,2 GB; la model card menciona pesos sincronizados de modelo y socket, sin especificar formato GGUF o safetensors) |

## Arquitectura y entrenamiento

La arquitectura es una pila de orquestación sobre un núcleo MoE alojado en GPU (`Qwen4-35B-A3B-CORTEX-v2`, 35B totales y 3B activos con routing nativo `k=8`), que según la model card se ejecuta en `llama-server` con dos slots (`-np 2`) y aislamiento de KV entre chat y embeddings para preservar más del 98 % de caché de prompt multi-turno. En paralelo, un centinela SSM ortogonal en CPU (AVX-512 BF16) expone trayectorias de profundidad por capas (L12, L24, L36, L46) para predicción de margen y detección de fuera de distribución: 104,4 ms y AUROC 1,0000 con `Mamba-370M`, 45,7 ms con `Mamba-130M` y 97,92x de aceleración. El resto del sistema lo forman módulos de control: bracketing conforme Mondrian (PAVA estratificado, sin violaciones en 0/7 frente a 2/7 en la versión previa), tres canales de e-detectores Kelly-Shiryaev-Roberts con 0,0000 de FPR en 10 000 pasos nulos, alineación hiperbólica lorentziana en H^16 (AUROC 0,9048 con `p_perm = 0,001`, proyección al disco de Poincaré en 0,066 ms en CPU), y control exacto de presupuesto de razonamiento mediante REFRAIN (-74,80 % de tokens de pensamiento en el nivel de 256t; parada de bucle a 64t y de convergencia a 96t).

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni si hubo entrenamiento propio del núcleo. Todos los números publicados corresponden a mediciones internas del autor sobre su propio pipeline, no a benchmarks estándar, y no se indica que hayan sido reproducidos de forma independiente. La model card menciona etiquetas think y un modo de razonamiento con presupuesto configurable por petición, pero no detalles de inicialización, preentrenamiento ni destilación.

## Capacidades

- Generación de texto y razonamiento encadenado con control de presupuesto de tokens de pensamiento (corte exacto a 64t en bucle, 96t en convergencia, 256t en el nivel de referencia).
- Funcionamiento con agentes y control multi-paso: la model card describe contratos de escalada con descomposición (Organ 18 RED), REFRAIN para streaming controlado y un "chronological inline tool spine" en la interfaz.
- Detección de sobreconfianza y fuera de distribución mediante centinela SSM en CPU (8/11 sondas de sobreconfianza silenciosa capturadas en la medición citada).
- Reparación determinista de payloads JSON malformados, vallas de código, comas finales y booleanos de Python en herramientas (5/5 reparados según el autor).
- Predicción de siguiente turno del usuario mediante inferencia activa (Organ 55) y memoria episódica de calibración persistente (Organ 53).
- Alineación de embeddings entre especies (núcleo Qwen y Mamba) en un hiperboloide de 16 dimensiones para entailment y clasificación de ramas (100 % en 24/24 según el autor).
- Capacidad multilingüe: no disponible; la metadata solo declara inglés.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Auditoría de bucles de razonamiento en producción: el sistema impone cortes deterministas de tokens de pensamiento (64t, 96t, 256t) y cierra bucles infinitos; es aplicable cuando se despliega un modelo con modo de razonamiento y se quiere acotar coste y latencia por petición.
- Detección de deriva y sobreconfianza en CPU sin coste de GPU: el centinela `Mamba-130M` expone trayectorias de capas en 45,7 ms con 0 MB de VRAM, útil como guardarraíl de segundo nivel en entornos donde la GPU está saturada.
- Reparación de salidas estructuradas de herramientas: la capa de reparación de JSON, vallas de código y comas finales encaja en pipelines de agentes que consumen APIs y producen salidas mal formadas con frecuencia.
- Verificación conforme de predicciones clasificatorias: el bracketing Mondrian con particiones ponderadas y libro de resultados Merkle permite dar intervalos de cobertura garantizada en clasificación tabular o de texto.
- Control de coste de tokens en asistentes multi-turno: el aislamiento de KV entre chat y embeddings rigiendo el 98 % de caché de prompt reduce el coste de peticiones repetidas con prefijos largos de hasta 16 384 tokens.
- Enrutamiento de escalada en agentes: los intervalos TACR de tres sensores (100 % de acierto declarado en retención) sirven para decidir cuándo un agente debe delegar en un humano o descomponer la tarea.
- Investigación metodológica en verificación de modelos: los 23 recibos `.symproof.json` documentados (78/78 repeticiones en sandbox, según el autor) pueden estudiarse como formato de certificación reproducible de experimentos, aunque sin validación externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta únicamente métricas internas del sistema (AUROC 1,0000 de detección OOD con `Mamba-370M`, AUROC 0,9048 en alineación hiperbólica con `p_perm = 0,001`, 0,0000 de FPR en 10 000 pasos nulos, 100 % de acierto en clasificación de ramas 24/24, -43,09 % de MAE en predicción de margen y 38-41,4 tok/s de generación con routing k=8). No hay cifras comparables de MMLU, GSM8K, HumanEval ni ninguna evaluación independiente.

## Requisitos de hardware

- VRAM para el núcleo neuronal: no disponible con precisión. Un MoE de 35B totales / 3B activos con KV cache `q8_0` a 16 384 tokens requiere varios decenas de GB si los pesos se cargan completos; la cuantización concreta de pesos no está documentada.
- Centinelas en CPU: 0 MB de VRAM (`Mamba-370M` en 104,4 ms y `Mamba-130M` en 45,7 ms con AVX-512 BF16), lo que permite operar en paralelo sin ocupar la GPU.
- GPU recomendadas: no disponibles. La model card no especifica modelo de GPU, solo "Exclusive-GPU Neural Core".
- Compatibilidad con GPU de consumo: no disponible; no se indica si el núcleo cabe en una RTX 4090 u otra GPU de gama alta.
- Despliegue: `llama-server` en C++ con `-c 16384 -np 2 --kv-unified --no-reasoning-preserve`; existe una opción `--turbo-k4` con 45,41 tok/s frente a 38-41,4 tok/s en k=8. No se documenta soporte de vLLM, Ollama ni TGI.
- Rendimiento declarado: 38-41,4 tok/s con routing k=8 nativo y 45,41 tok/s con `--turbo-k4`; latencia del centinela SSM entre 45,7 ms y 104,4 ms; proyección hiperbólica 0,066 ms en CPU. No hay cifras de concurrencia ni de latencia de primera token fuera de las aquí indicadas.

## Comparativa con modelos similares

No se dispone de modelos comparables con información verificable. SymbioteAI no es un modelo individual sino una pila de orquestación sobre un núcleo denominado `Qwen4-35B-A3B-CORTEX-v2` cuyos pesos, arquitectura detallada y procedencia no están publicados en la información disponible.

| Aspecto | SymbioteAI (pila completa) | Modelo comparable |
|---|---|---|
| Parametros | 35B totales / 3B activos (nucleo) | no disponible |
| Contexto | 16 384 tokens | no disponible |
| Benchmarks estandar | no publicados | no disponible |
| Licencia | MIT | no disponible |
| Artefactos publicados | Repo de 0,2 GB con recibos y código | no disponible |

## Limitaciones y advertencias

- El repositorio ocupa 0,2 GB, lo que no puede contener los pesos de un modelo de 35B parámetros; cualquier usuario que espere descargar y ejecutar el modelo directamente no encontrará esos pesos en este espacio.
- No hay benchmarks estándar ni validación independiente: todas las cifras (AUROC 1,0000, 100 % de acierto, -74,80 % de tokens) proceden de documentación propia sin reproducción externa verificable.
- La model card está redactada en un vocabulario idiosincrásico ("órganos", "mando central", "Papers XIII-XLIII") y remite a una página personal; no reemplaza la documentación técnica habitual de un modelo.
- El único idioma declarado es inglés; no hay evaluación de capacidades multilingües pese a la licencia MIT.
- La licencia MIT se aplica al artefacto publicado, pero no está claro qué cubre exactamente ni si los derechos se extienden a los pesos o códigos de terceros citados (`Qwen4`, `Mamba`), que tienen sus propias licencias.
- La dependencia de scripts propios, una librería no estándar (`symbioteos`) y un servidor parcheado específico limita el despliegue fuera del entorno del autor.
- El riesgo de alucinación del núcleo subyacente no está evaluado; las métricas declaradas se centran en mecanismos de control, no en calidad de generación.
- Los módulos descritos (conformal, detección OOD, alineación hiperbólica) requieren calibración específica por dominio; no se documentan campañas de calibración en producción.
- No se documentan sesgos conocidos, pero tampoco evaluaciones de sesgo sobre el núcleo neuronal citado.

## Enlaces

- Hugging Face: https://huggingface.co/unifiedenergy11/SymbioteAI
- Documentación y Papers XIII-XLIII: https://jacksonjp0311-gif.github.io/symbioteos/
- Lineaje fundacional (Papers I-XII): https://jacksonjp0311-gif.github.io/symbioteos/cortex-archive.html
- Programa CORTEX Artificial Cognition: https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/
- Recibos de verificación citados en la model card: `receipts/paper17_20model_moe_atlas.symproof.json`, `receipts/paper43_scientific_truth_v36.symproof.json` (relativos al repositorio)
