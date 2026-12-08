# Synapsr/troer-max-v0.2

## Resumen

Troer Max v0.2 es un adaptador LoRA de traducción automática especializado en bretón (incluyendo las variantes gwenedeg/vannetais y el estándar peurunvan) y gallo, en ambas direcciones con el francés. Lo desarrolla Synapsr, un proyecto independiente centrado en tecnologías lingüísticas para lenguas minoritarias de Bretaña. El modelo parte de `google/translategemma-12b-it` (en su versión cuantizada a 4 bits de `mlx-community`) y añade un adaptador de bajo rango entrenado específicamente para el par br/gallo ↔ fr.

El modelo resuelve un problema concreto: los traductores comerciales y los grandes modelos multilingües tienen un rendimiento muy pobre en bretón y prácticamente nulo en gallo. Según los datos del autor, TranslateGemma-12B sin ajuste obtiene 30,02 chrF++ en su suite BrezhBench v1, mientras que este adaptador alcanza 54,96 chrF++ y 31,98 BLEU en el conjunto global de 48 ítems (6 pistas, incluyendo dialectos y gallo).

Esta versión está marcada como legacy/archivada por el propio autor, que recomienda versiones posteriores (troer-max-v0.5, troer-pro-v0.2, troer-mini-v0.2) para mayor precisión y compatibilidad. Se mantiene publicada por reproducibilidad. El paquete ocupa unos 67 MB (repo de 0,1 GB) y está pensado para ejecutarse con MLX en hardware Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de TranslateGemma-12B) con adaptador LoRA |
| Parametros totales | 12B (modelo base); el adaptador LoRA es de bajo rango (tamano del paquete ~67 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (mlx-community/translategemma-12b-it-4bit); adaptador LoRA en precision propia |
| Idiomas soportados | Bretón (peurunvan, gwenedeg/vannetais, KLT oral) y gallo, en ambas direcciones con francés (br, fr) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | MLX (adaptador LoRA sobre base MLX 4-bit); no se indica GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre `mlx-community/translategemma-12b-it-4bit`, que a su vez deriva de `google/translategemma-12b-it`. Es decir, la arquitectura subyacente es la de un transformer decoder-only de 12 000 millones de parámetros, cuantizado a 4 bits para ejecución local en MLX. El adaptador añade capacidad específica para traducción bretón/gallo ↔ francés sin reentrenar el modelo completo.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO. El autor menciona un corpus denominado Mega-Corpus v6 (590 449 filas) usado para auditoría de fuga de datos (LeakageFirewall), y una suite de evaluación propia, BrezhBench v1, con 48 ítems en 6 pistas y "zero leakage". Los benchmarks declarados no están verificados (verified: false).

## Capacidades

- Traducción automática bretón ↔ francés y gallo ↔ francés, en ambas direcciones.
- Cobertura de variantes dialectales del bretón: peurunvan (estándar), gwenedeg/vannetais, KLT oral/radio.
- Manejo de mutaciones y sintaxis del bretón (pista específica de evaluación).
- Traducción de terminología y topónimos.
- Traducción de gallo (Haute-Bretagne).
- Tarea declarada: translation (pipeline de Hugging Face).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de documentación institucional bretón ↔ francés: el adaptador está afinado para registro estándar (peurunvan, 66,95 chrF++) y terminología, adecuado para señalética, webs públicas y textos administrativos.
- Localización de contenidos radiofónicos y orales (KLT): la pista oral/radio obtiene 52,5 chrF++, útil para subtitulado y transcripción-traducción de emisiones en bretón.
- Preservación y edición de textos en gallo: con 42,61 chrF++ en gallo, sirve para digitalizar y traducir material de Haute-Bretagne que otras herramientas no cubren (Google Translate, DeepL y NLLB no soportan gallo).
- Traducción de patrimonio dialectal (gwenedeg/vannetais): 38,56 chrF++, útil para archivos y corpus dialectales, aunque con menor fiabilidad que el estándar.
- Herramientas educativas de aprendizaje de bretón: traducción asistida br↔fr para materiales didácticos, con revisión humana dado el carácter no verificado de las métricas.
- Investigación en lenguas minoritarias: punto de partida reproducible (versión archivada) para comparativas y experimentos de MT de bajos recursos sobre base Gemma.
- Integración en flujos locales en Apple Silicon: al ser MLX 4-bit, permite traducción en un Mac sin depender de la nube, útil para privacidad de textos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en BrezhBench v1, suite de 48 ítems y 6 pistas:

| Metrica | Valor |
|---|---|
| chrF++ (global, 6 pistas, 48 items) | 54,96 |
| BLEU (global, 6 pistas, 48 items) | 31,98 |
| Fidelidad gramatical simbolica | 98,48 |
| chrF++ (Peurunvan, estandar) | 66,95 |
| chrF++ (Mutaciones y sintaxis) | 63,11 |
| chrF++ (Oral radio / KLT) | 52,50 |
| chrF++ (Vannetais / gwenedeg) | 38,56 |
| chrF++ (Terminologia y toponimos) | 64,71 |
| chrF++ (Gallo, Haute-Bretagne) | 42,61 |

Comparativa declarada en la model card sobre la misma suite de 48 ítems (chrF++ global):

| Solucion | Global 48 (chrF++) |
|---|---|
| Troer Max v0.4 (pico) | 63,73 |
| Troer Max v0.5 (pico) | 59,42 |
| Portail OPAB (ed. 2026) | 54,29 |
| Google Translate | 50,09 |
| Troer Pro v0.2 (3B) | 50,02 |
| Troer Mini v0.2 (484M) | 48,44 |
| lgrobol M2M-100 418M | 30,08 |
| TranslateGemma-12B base (zero-shot) | 30,02 |
| Google MADLAD-400 3B | 26,73 |
| Apertium | 12,63 |

El autor también referencia una evaluación externa en Meta/Mozilla BOUQuET (200 frases) para versiones posteriores, pero no se aportan cifras de esta versión v0.2 en dicha evaluación.

## Requisitos de hardware

- El modelo base es de 12B parámetros en 4 bits; la inferencia requiere una GPU con memoria suficiente para un modelo de ese tamaño cuantizado (estimación orientativa: en torno a 7-9 GB de VRAM para pesos 4-bit, más overhead de contexto; cifra no confirmada en la información disponible).
- El adaptador LoRA añade solo ~67 MB, por lo que no incrementa de forma significativa los requisitos.
- Runtime declarado: MLX, orientado a Apple Silicon (Mac con chip M-series con memoria unificada suficiente). No se documenta soporte para CUDA en esta versión.
- Opciones de despliegue: MLX (librería indicada). No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ global (BrezhBench 48) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Troer Max v0.2 (este) | 12B + LoRA | No disponible | 54,96 | Gemma | MLX, HF |
| Troer Pro v0.2 | 3B (T5) | No disponible | 50,02 | Apache 2.0 | HF |
| Troer Mini v0.2 | 484M | No disponible | 48,44 | MIT | HF, CPU/movil |
| TranslateGemma-12B base | 12B | No disponible | 30,02 | Gemma | HF |
| Google MADLAD-400 3B | 3B | No disponible | 26,73 | Abierta | HF |

Frente a las alternativas, este adaptador ofrece la mayor puntuación chrF++ global de la comparativa declarada, a costa de depender de MLX y de la licencia Gemma (menos permisiva que Apache 2.0 o MIT de Troer Pro y Mini).

## Limitaciones y advertencias

- Versión marcada como legacy/archivada por el autor; se recomienda usar troer-max-v0.5, troer-pro-v0.2 o troer-mini-v0.2 para producción.
- Métricas declaradas por el autor y no verificadas (verified: false); deben tomarse con cautela.
- Rendimiento notablemente inferior en vannetais/gwenedeg (38,56 chrF++) y gallo (42,61 chrF++) que en el estándar peurunvan (66,95).
- Solo cubre bretón/gallo ↔ francés; no es un modelo multilingüe general.
- Dependencia del runtime MLX y de Apple Silicon; no se confirma compatibilidad con ecosistemas CUDA.
- Licencia Gemma: restricciones de uso comercial según los términos de Google Gemma; revisar antes de desplegar.
- Riesgo de alucinación y de errores en terminología especializada; se recomienda revisión humana en textos críticos.
- No se documentan sesgos específicos, longitud de contexto ni datos de entrenamiento detallados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-max-v0.2
- Version recomendada Troer Max v0.5: https://huggingface.co/Synapsr/troer-max-v0.5
- Troer Pro v0.2: https://huggingface.co/Synapsr/troer-pro-v0.2
- Troer Mini v0.2: https://huggingface.co/Synapsr/troer-mini-v0.2
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Base cuantizada MLX: https://huggingface.co/mlx-community/translategemma-12b-it-4bit
- Dataset de evaluacion externo BOUQuET: https://huggingface.co/datasets/facebook/bouquet
- Perfil del autor: https://huggingface.co/Synapsr
