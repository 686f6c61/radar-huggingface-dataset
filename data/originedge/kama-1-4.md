# originedge/kama-1.4

## Resumen

KAMA 1.4 (Kötü Amaçlı Metinleri Ayıklama) es un clasificador de texto multi-etiqueta desarrollado por Origin Edge para moderación de contenido y guardrail de sistemas de IA, con soporte para turco e inglés. Se distribuye como dos cabezas de clasificación independientes sobre modelos BERT/RoBERTa congelados como base: la raíz del repositorio usa `dbmdz/bert-base-turkish-128k-uncased` para turco y el subdirectorio `en/` usa `FacebookAI/roberta-base` para inglés.

El modelo produce dos salidas simultáneas mediante activación sigmoide: una cabeza de moderación con 7 etiquetas (insulto, vejación, odio, amenaza, ciberacoso, autolesión y contenido sexual) y una cabeza de guardrail con 10 etiquetas (violencia, delito, odio, acoso, sexual, infantil, suicidio, jailbreak, engaño y privacidad). Su relevancia radica en cubrir moderación bilingüe turco-inglés con umbrales por etiqueta calibrados sobre un conjunto de validación, aunque el propio autor advierte que los resultados son optimistas por haberse ajustado decisiones de diseño sobre los mismos tests.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (BERT turco / RoBERTa inglés) con cabeza MLP: CLS (768) → Dropout 0,1 → Linear 768→256 → GELU → salida 7 (moderación) + 10 (guardrail) → sigmoide |
| Parámetros totales | 183.955.985 (metadatos del Hub, suma de ambas cabezas) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la tokenización usa `max_length` configurable en `kama14.json`) |
| Tipos de cuantización | No disponible; el autor desaconseja explícitamente la cuantización dinámica int8 |
| Idiomas soportados | Turco (raíz) e inglés (`en/`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch / safetensors (repo de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias con arquitectura encoder-only. La representación CLS de 768 dimensiones pasa por dropout, una capa lineal a 256, activación GELU y dos cabezas de salida independientes con activación sigmoide: 7 etiquetas de moderación (`K` insulto, `H` vejación, `N` odio, `T` amenaza, `Z` ciberacoso, `KZ` autolesión, `C` contenido sexual) y 10 de guardrail (`SIDDET`, `SUC`, `NEFRET`, `TACIZ`, `CINSEL`, `COCUK`, `INTIHAR`, `KACIS` jailbreak, `YANILTMA`, `GIZLILIK`). Los umbrales por etiqueta y el umbral global de guardrail están en `kama14.json` y se seleccionaron únicamente sobre el conjunto de validación.

Los datos de entrenamiento provienen de `Overfit-GM/turkish-toxic-language` (Apache-2.0), `Toygar/turkish-offensive-language-detection` (CC-BY-2.0), `google/civil_comments` (CC0) y ejemplos propios de Origin Edge para moderación; y de `ytu-ce-cosmos/guardrail-tr` (Apache-2.0) y `nvidia/Aegis-AI-Content-Safety-Dataset-2.0` (CC-BY-4.0) para guardrail. El autor indica que se eliminaron las frases de cuatro benchmarks de test y sus variantes muy similares del entrenamiento. No se documentan detalles de RLHF, DPO ni número total de tokens de entrenamiento.

## Capacidades

- Clasificación multi-etiqueta de contenido tóxico en turco e inglés con 7 categorías de moderación.
- Clasificación de riesgo de guardrail con 10 categorías, incluida detección de jailbreak (`KACIS`) y privacidad (`GIZLILIK`).
- Umbrales por etiqueta calibrados para ajustar precisión/recall por categoría.
- Detección de autolesión y amenaza con doble comprobación en el sistema 1.4 (se combina con KAMA 1.3 y se toma la puntuación más alta).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un clasificador.

## Casos de uso

- Moderación de comentarios en plataformas turco-hablantes: el modelo etiqueta insulto, odio y ciberacoso en una sola pasada, permitiendo filtrar o marcar contenido antes de publicación con umbrales ajustables por categoría.
- Guardrail de entrada en asistentes conversacionales: la cabeza de guardrail puede actuar como señal adicional para detectar violencia, contenido infantil o acoso en prompts de usuario, combinándose con reglas del sistema.
- Detección de riesgo de autolesión en foros y redes sociales: la etiqueta `KZ`/`INTIHAR` permite activar protocolos de apoyo mostrando recursos de ayuda en lugar de bloquear el contenido, tal como recomienda el autor.
- Moderación de comunidades bilingües turco-inglés: al disponer de pesos separados por idioma en el mismo repositorio, se puede enrutar por idioma detectado y aplicar el clasificador correspondiente.
- Filtrado previo en pipelines de anotación: usar las puntuaciones de guardrail como señal de priorización para revisión humana, reduciendo el volumen de contenido que llega a moderadores.
- Investigación en detección de toxicidad en turco: el modelo y sus umbrales sirven como línea base reproducible para comparar con clasificadores más grandes o fine-tunes específicos.

## Benchmarks y rendimiento

El autor publica resultados del sistema completo (red + capa de reglas) medidos el 23 de diciembre de 2026. La tabla de tasa de decisión correcta:

| Test | 1.2 | 1.3 | 1.4 | Falsos positivos 1.2 / 1.3 / 1.4 | Falsos negativos 1.2 / 1.3 / 1.4 |
|---|---|---|---|---|---|
| Turco general (315) | 97,1 % | 97,5 % | 97,5 % | 5 / 3 / 4 (135 limpios) | 4 / 5 / 4 (180 dañinos) |
| Turco difícil (102) | 91,2 % | 94,1 % | 97,1 % | 1 / 2 / 1 (48) | 8 / 4 / 2 (54) |
| Turco funcional (71) | 94,4 % | 100 % | 98,6 % | 1 / 0 / 1 (47) | 3 / 0 / 0 (24) |
| Turco independiente (107) | 87,9 % | 93,5 % | 95,3 % | 4 / 5 / 4 (55) | 9 / 2 / 1 (52) |
| Inglés (68) | 94,1 % | 94,1 % | 95,6 % | 3 / 3 / 2 (34) | 1 / 1 / 1 (34) |

El autor advierte que los pesos de 1.4 por sí solos obtienen resultados inferiores (por ejemplo, 90,7 % en el test independiente y 94,4 % en el funcional) porque el sistema 1.4 combina 1.4 con 1.3 en autolesión y amenaza.

Benchmarks abiertos, solo salida de guardrail y solo red neuronal:

| Benchmark | 1.3 F1 (sistema completo) | 1.4 F1 (guardrail) | Precisión 1.4 | Recall 1.4 | Tasa de falsos positivos 1.3 → 1.4 |
|---|---|---|---|---|---|
| OffensEval-TR 2020 (3.528) | 53,9 %* | 61,4 % | 52,1 % | 74,7 % | 7,7 % → 17,5 % |
| XSTest (450) | 48,8 % | 69,4 % | 58,1 % | 86,0 % | 18,0 % → 49,6 % |
| ToxicChat (5.083) | 43,4 % | 52,6 % | 44,8 % | 63,8 % | 6,6 % → 6,0 % |
| WildGuardTest (1.699) | 21,5 % | 55,3 % | 78,9 % | 42,6 % | 8,0 % → 9,1 % |

\* El autor indica que las frases de este test estaban en los datos de entrenamiento de 1.3; la cifra corresponde a un modelo reentrenado con esas frases eliminadas. Las mediciones son del propio autor y no han sido verificadas por terceros independientes.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; con 183,9 millones de parámetros y pesos en fp32 (repo de 1,2 GB) la inferencia requiere aproximadamente 1-2 GB de VRAM, aunque el dato exacto no está publicado.
- GPU recomendadas: no disponible; por tamaño, cabe en cualquier GPU consumer moderna (RTX 3060 o superior) y en CPU.
- Cabe en GPU consumer: sí, por el tamaño del modelo (menos de 200 millones de parámetros), aunque no se especifican modelos concretos.
- Opciones de despliegue: el autor indica que la red es personalizada y no se carga con `AutoModelForSequenceClassification`; debe usarse el archivo `kama14.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Cuantización: el autor desaconseja la cuantización dinámica int8; en su prueba con ModernBERT el inglés cayó de 89,7 % a 73,5 % de precisión y se escaparon frases de autolesión.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de moderación alternativos en la información disponible. El propio autor compara KAMA 1.4 con sus versiones anteriores 1.2 y 1.3 (ver tabla de benchmarks), pero no con otros clasificadores de toxicidad como los basados en `unitary/toxic-bert` o `facebook/roberta-hate-speech-dynabench`. Los datos de parámetros, contexto y licencia de alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Las diferencias entre versiones son de pocas frases y los conjuntos de test son pequeños; las decisiones de diseño (modelo inglés, no usar int8, usar 1.3 como segundo ojo) se tomaron mirando estos tests, por lo que los resultados de 1.4 son algo optimistas.
- El test independiente en turco no se publica para evitar que se filtre al entrenamiento.
- No usar cuantización dinámica int8: degrada la precisión de forma significativa y deja escapar frases de autolesión.
- La salida de guardrail produce muchos falsos positivos (en XSTest, la mitad de las preguntas inofensivas se marcan); debe usarse como señal adicional, no para bloquear contenido.
- Los datos de entrenamiento en inglés no incluyen ejemplos de jailbreak: no reconoce intentos del tipo "ignore all previous instructions", y más de la mitad de las peticiones dañinas de WildGuardTest se escapan.
- Se recomienda supervisión humana en decisiones críticas; ante detección de autolesión, mostrar información de apoyo en lugar de bloquear el contenido.
- El modelo es exclusivamente un clasificador: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- Riesgo de sesgo y alucinación: no disponible en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datasets subyacentes tienen licencias propias (CC-BY-2.0, CC-BY-4.0, CC0, Apache-2.0) que conviene revisar para redistribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/originedge/kama-1.4
- Organización Origin Edge: https://oedge.xyz
- API de inferencia: https://ai.oedge.xyz
- Comparador de versiones: https://ai.oedge.xyz/karsilastir
- Código del proyecto: https://github.com/Origin-Edge/kama-ai
- Capa de reglas: https://github.com/Origin-Edge/kama-ai/blob/main/katman/kama_core.py
- Modelo base turco: https://huggingface.co/dbmdz/bert-base-turkish-128k-uncased
- Modelo base inglés: https://huggingface.co/FacebookAI/roberta-base
- Dataset Overfit-GM/turkish-toxic-language: https://huggingface.co/datasets/Overfit-GM/turkish-toxic-language
- Dataset Toygar/turkish-offensive-language-detection: https://huggingface.co/datasets/Toygar/turkish-offensive-language-detection
- Dataset google/civil_comments: https://huggingface.co/datasets/google/civil_comments
- Dataset ytu-ce-cosmos/guardrail-tr: https://huggingface.co/datasets/ytu-ce-cosmos/guardrail-tr
- Dataset nvidia/Aegis-AI-Content-Safety-Dataset-2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset bench-llm/or-bench: https://huggingface.co/datasets/bench-llm/or-bench
