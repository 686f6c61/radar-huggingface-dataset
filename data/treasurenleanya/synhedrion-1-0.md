# treasurenleanya/Synhedrion-1.0

## Resumen

Synhedrion 1.0 es un sistema de vision-lenguaje médico publicado por Kynox AI (autor `treasurenleanya` en Hugging Face) y etiquetado como `research release — not a medical device`. No es un modelo entrenado desde cero ni un checkpoint fusionado con tensores: es un consejo enrutado (*council*) que combina 25 modelos únicos de imagen médica y codificadores de distintas modalidades, seleccionados según la modalidad detectada en los píxeles del estudio.

El sistema suma 148,27B de parámetros distribuidos en 19 slots de codificadores (8,10B), 6 slots de votantes (5 utilizables: MedGemma-4B, CheXagent-8B, MedGemma-27B, Lingshu-32B y HuatuoGPT-V-34B), 2 redactores (Lingshu-32B y MedGemma-27B) y 1 checkpoint únicamente revisor (Hulu-Med-32B). La decisión de qué hallazgo se publica en el informe sigue un quórum ponderado: 3 de 6 en rutas completas y 2 de 3 en rutas reducidas, con umbrales de puntuación y acuerdo.

Su relevancia ahora es metodológica: propone un contrato verificable de enrutado, evidencia espacial (cajas, máscaras con Dice, medidas), redacción y revisión, con barrido de seguridad en cada estudio. El repo ocupa 943,2 GB y la inferencia se plantea sobre un único B300 de 288 GB de HBM3e.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble enrutado de vision-lenguaje médico (25 modelos únicos, 27 slots); no es un transformer único ni un tensor-merge |
| Parametros totales | 148,27B (19 slots de codificador: 8,10B; 6 slots votantes; 2 redactores; 1 revisor) |
| Parametros activos | No aplica (no es MoE); por petición solo se sirven los seats enrutados y el council permanece residente en una B300 |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (codificadores/probes y redactores), fp8 weight-only con fallback a bf16 (votantes) |
| Idiomas soportados | no disponible |
| Licencia | `other` (licencia `mixed-upstream`; pesos redistribuidos bajo sus licencias aguas arriba, ver `LICENSES.md`) |
| Formato de pesos | safetensors (redistribuciones directas de archivos upstream con LFS); manifiesto en `indexes/weight_manifest.json` |

## Arquitectura y entrenamiento

Synhedrion 1.0 no se entrena como un modelo monolítico: es un pipeline de consejo con cinco etapas. Primero, un enrutador lee estadísticas de imagen y layout (con metadatos DICOM como contraste) para elegir la modalidad con `p(m|x) = softmax(f_router(x))`, aceptando la ruta solo si el margen top-2 cumple `Δ = p₁ − p₂ ≥ δ_route`. Segundo, los codificadores de la modalidad producen representaciones `z_m = φ_m(x)` en fp16 con revisión fijada, cargadas desde almacenamiento local. Tercero, los seats votantes responden de forma independiente y adjuntan evidencia espacial: cajas normalizadas `(x₀,y₀,x₁,y₁)` y máscaras puntuadas con `Dice = 2|A∩B| / (|A|+|B|)`. Cuarto, el quórum se calcula como `Q = Σ_f w_f · s_f` con `Σ w_f = 1` y `w_f ≤ 0.60`, y acuerdo `A = 1 − Var_f(s_f)`; un hallazgo solo se publica si `Q ≥ τ_q`, `A ≥ τ_a` y existe evidencia. Quinto, dos redactores componen la prosa a partir de hallazgos verificados y un checkpoint revisor arbitra el texto en disputa.

La calibración por experto se expresa con `Se = TP/(TP+FN)`, `FPR = FP/(FP+TN)` y la métrica publicada FP/TP; cada experto se autoseñala al superar su presupuesto. La puntuación `confidence` es un score de evidencia derivado del escaneo o una cuota de acuerdo ponderado, no una probabilidad diagnóstica, salvo que exista un calibrador ajustado. Se incluye un barrido de seguridad que comprueba cuerpos extraños, dispositivos, fractura, hemorragia, neumotórax, masa/nódulo, artefactos y manipulación sintética en todos los estudios. No se describen datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO, porque los pesos son releases upstream redistribuidos sin adaptador Kynox.

## Capacidades

- Generación de informes de imagen médica en pipeline `image-text-to-text` (entrada imagen + texto, salida texto).
- Enrutado de modalidad basado en píxeles, con metadatos DICOM como comprobación cruzada, no en el nombre del archivo.
- Evidencia espacial por hallazgo: cajas delimitadoras normalizadas, máscaras y regiones de mapa de calor con su modelo de origen.
- Segmentación con prompt mediante MedSAM (no hay detector no solicitado de fracturas ni de balas).
- Quórum ponderado con reglas específicas por ruta (3 de 6 y 2 de 3) y umbrales de puntuación y acuerdo.
- Redacción de prosa por dos redactores separados y arbitraje por un revisor dedicado (Hulu-Med-32B, solo en modo revisor).
- Barrido de seguridad configurado para cuerpos extraños, dispositivos, fractura, hemorragia, neumotórax, masa/nódulo, artefacto y manipulación sintética.
- Bloqueo de diagnóstico para imágenes sintéticas declaradas o detectadas.
- Reproducibilidad offline: `HF_HUB_OFFLINE=1`, sin `HF_TOKEN`, sin descargas en tiempo de petición, con restauración desde snapshot de memoria GPU tras scale-to-zero.
- Tool calling, agentes multi-paso, capacidades multilingües o modo de razonamiento con etiquetas think: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en visión-lenguaje médico: el sistema permite evaluar un protocolo de consejo con quórum y evidencia espacial frente a modelos individuales, usando el arnés descrito en `evaluation/README.md` antes de publicar métricas.
- Triage asistido de radiografías y estudios de imagen en entorno de investigación: el enrutador decide la modalidad y los votantes emiten hallazgos que solo se promocionan si alcanzan el umbral de quórum, lo que reduce la variabilidad frente a un único modelo.
- Generación de borradores de informe con revisión humana obligatoria: los dos redactores componen la prosa a partir de hallazgos verificados y el revisor arbitra el texto disputado, encajando en un flujo donde un clínico titulado revisa cada salida.
- Añadir un verificador independiente a pipelines existentes de IA médica: HuatuoGPT-V-34B como checkpoint revisor, con la salvedad de que Hulu-Med-32B no está operativo por stack de procesador incompleto.
- Comprobaciones de seguridad de dispositivo médico o cuerpo extraño: el barrido de seguridad se ejecuta en todos los estudios, lo que lo hace útil como segunda barrera en revisión de series.
- Evaluación de arquitecturas ensemble en el sector salud: los índices de pesos y manifiesto permiten auditar procedencia, licencia y requisitos de aprobación de cada componente.
- Despliegue de servicio con coste intermitente: el patrón `min_containers=0` más snapshot de memoria GPU encaja en servicios de investigación con picos esporádicos, siempre que se acepte restauración desde snapshot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que en esta release no hay manifiestos de evaluación o validación completados: `evaluation/benchmarks/` y `evaluation/validation/` describen el protocolo y están vacíos de resultados. Tampoco hay comparación cabeza a cabeza contra MedGemma (4B o 27B) ni cifras de precisión, latencia o disponibilidad sin un manifiesto de ejecución. La reducción de falsos positivos se reporta por experto como FP/TP, mientras que la precisión expresada como cuota de aciertos no está publicada.

## Requisitos de hardware

- El council completo está pensado para permanecer residente en una Modal B300 de 288 GB de HBM3e; el repo ocupa 943,2 GB.
- Codificadores: 8,10B de parámetros efectivos cargados en fp16 por loaders locales (timm, transformers, open_clip cuando hace falta).
- Votantes: fp8 weight-only con fallback a bf16; el grueso de los 148,27B está en votantes y redactores, de modo que la VRAM real depende fuertemente de cuántos seats se mantengan residentes.
- Enrutador: detector de modalidad ligero ejecutado en CPU.
- Un desglose exacto de VRAM por cuantización no está publicado; la única cifra verificable es el objetivo de 288 GB para la B300.
- No cabe en GPU de consumidor (24 GB, RTX 4090) si se pretende mantener el council completo residente; para pruebas aisladas solo sería viable un subconjunto de codificadores y modelos pequeños como MedGemma-4B o CheXagent-8B en fp16/bf16, sin quórum completo.
- Opciones de despliegue mencionadas: transformers sobre Modal B300 para el council, loaders locales de timm/transformers/open_clip para codificadores, enrutador en CPU, y `min_containers=0` con snapshot de memoria GPU. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card señala que la restauración "en segundos" es un objetivo hasta que `docs/DEPLOY.md` registre una ejecución medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Synhedrion 1.0 | 148,27B (ensemble) | no disponible | Council enrutado de VLM médicos con quórum y revisor | mixed-upstream (`other`) | Hugging Face, librería `kynox`, 943,2 GB, 383 descargas |
| MedGemma-4B | 4B (según model card) | no disponible | VLM médico open individual | no disponible en la fuente | no disponible |
| MedGemma-27B | 27B (según model card) | no disponible | VLM médico open individual | no disponible en la fuente | no disponible |
| Hulu-Med-32B | 32B (según model card) | no disponible | VLM médico, en esta release solo como revisor | no disponible en la fuente | incluido en Synhedrion, stack de procesador incompleto |

Comparativa de rendimiento entre Synhedrion 1.0 y los modelos individuales: no disponible, ya que el autor declara no publicar comparación cabeza a cabeza ni cifras por manifiesto. La principal diferencia observada es arquitectónica: Synhedrion agrega consejo, quórum y revisión sobre releases upstream, no mejora un único checkpoint de forma estandarizada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico y cada estudio debe revisarlo un clínico cualificado.
- Sin resultados de evaluación publicados: las carpetas de benchmarks y validación contienen el protocolo, no métricas.
- Riesgo de alucinación: la confianza reportada no es probabilidad diagnóstica salvo calibrar; conviene mitigar mediante evidencia obligatoria y revisión humana.
- Hulu-Med-32B: sus pesos están incluidos, pero el stack de procesador upstream está incompleto, por lo que solo opera como revisor y no como votante.
- Solo cinco de los seis votantes son operativos, lo que reduce el margen de los quórums 3 de 6 si cae alguno adicional.
- Licencia mixta: componentes upstream research-only o que exigen aprobación; están marcados en `LICENSES.md`, `config/model_registry.json` e `indexes/weight_manifest.json`. Requiere revisión jurídica antes de cualquier uso comercial.
- No se describe ningún detector no solicitado de fracturas ni de cuerpos extraños; la segmentación puntuada va por MedSAM y solo bajo prompt.
- Las imágenes sintéticas se bloquean para diagnóstico cuando se declaran o se detectan; no se especifica la fiabilidad del detector de manipulación.
- Idiomas y longitud de contexto: no disponibles, por lo que la planificación de despliegue multilingüe o de estudios con cientos de vistas DICOM no puede dimensionarse con datos publicados.
- Restauración "en segundos" tras scale-to-zero: mencionada como objetivo hasta medición documentada, con riesgo de latencia en arranque en frío.
- Reproducibilidad dependiente del almacenamiento local: el servicio asume volumen montado con rutas fijas y `HF_HUB_OFFLINE=1`; sin ese volumen, el sistema no puede inicializar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/treasurenleanya/Synhedrion-1.0
- Licencias: https://huggingface.co/treasurenleanya/Synhedrion-1.0/blob/main/LICENSES.md
- Documentación de despliegue (referenciada por la model card): `docs/DEPLOY.md` dentro del repositorio
- Protocolo de evaluación (referenciado): `evaluation/README.md`
- No se proporcionan otros enlaces web, papers, blogs o repositorios en la información disponible.
