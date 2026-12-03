# rrnadesu/C9P-PAM-MoE-LNN

## Resumen

C9P-PAM-MoE-LNN es un modelo de predicción de especificidad PAM para sistemas CRISPR-Cas9, desarrollado por el autor independiente rrnadesu. Se construye sobre el modelo de lenguaje de proteínas ESM2 (650M parámetros, `facebook/esm2_t33_650M_UR50D`) mediante un adaptador LoRA aplicado a las 33 capas del backbone, combinado con una cabeza híbrida que integra una red neuronal líquida (Liquid Neural Network, concretamente Bi-CfC) con un Transformer y un Mixture-of-Experts disperso. El objetivo es predecir la secuencia PAM (10 posiciones sobre el alfabeto A/C/G/T) que un Cas9 concreto reconocerá, una tarea central para el diseño de editores genéticos con mayor especificidad.

El modelo aborda un problema práctico de biología computacional: dado un dominio PID de Cas9, estimar su preferencia PAM sin necesidad de ensayos húmedos exhaustivos. Frente al modelo oficial de Profluent Bio (650M parámetros completos, ajuste total), C9P entrena solo 48,51M parámetros (7,4%) y obtiene métricas comparables o ligeramente superiores en los benchmarks `_nolit` reportados por el autor, con una reducción direccional de la divergencia InfoKL de en torno al 10%.

Es relevante ahora porque demuestra que técnicas de eficiencia de parámetros (LoRA full-depth + MoE + LNN) pueden igualar o superar a un fine-tuning completo en una tarea biológica especializada, entrenando en una única GPU de consumo (RTX 5060 Ti, 16 GB VRAM) en menos de 9 horas. El repositorio incluye 14 checkpoints para reproducibilidad y ablaciones controladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM2 (transformer) con LoRA full-33 + cabeza híbrida Transformer + MoE disperso + Bi-CfC Liquid Neural Network |
| Parametros totales | 650M (backbone ESM2) + 48,51M entrenables (7,4% del total) |
| Parametros activos | no disponible (el MoE es de cabeza; no se detalla el reparto de expertos activos) |
| Longitud de contexto | 512 tokens (max_length en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos entrenables en bf16; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no aplica (modelo de secuencias de proteínas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model_trainable.safetensors`, 194,1 MB) + `config.json` |

## Arquitectura y entrenamiento

El modelo parte del backbone ESM2 `esm2_t33_650M_UR50D` congelado y le aplica LoRA de rango 24 sobre las 33 capas (denominado "Full-33 LoRA"). Sobre las representaciones del backbone se sitúa una cabeza híbrida que combina tres componentes: un Transformer, un Mixture-of-Experts disperso y una red neuronal líquida Bi-CfC (Closed-form Continuous-time) con compuertas. La innovación principal es esta cabeza híbrida, que en la ablación controlada supera a una MLP simple de 2 capas con significación estadística alta en todas las particiones (VAL +0,0405 en AugCos, p < 0,0001; LIT 111 +0,0548, p < 0,0001).

El entrenamiento usa el dataset `Profluent-Bio/protein2pam-training-data` (14.132 secuencias Cas9, 90% del CRISPR-Cas Atlas, excluyendo etiquetas PAM de origen "Literature"), con una partición de validación de 1.575 secuencias sin solapamiento de clústeres. Emplea una función de pérdida compuesta con InfoKL como término primario, EMA de 0,992 y semilla 42. El entrenamiento completo (fases S1+S2) consumió 8,61 horas de GPU en una RTX 5060 Ti. No se documenta uso de RLHF ni DPO (no aplica a esta tarea).

## Capacidades

- Predicción de especificidad PAM para dominios PID de Cas9: genera una distribución de probabilidad (1, 10, 4) sobre las 10 posiciones PAM y el alfabeto A/C/G/T.
- Modelado de proteínas mediante el backbone ESM2 subyacente (representaciones de secuencias de hasta 512 residuos).
- Calibración endógena de confianza: el ranking por `pred_conf` reduce el error InfoKL entre un 35,5% y un 38,0% con cobertura Top-50%.
- Generalización out-of-distribution: evaluado en cohortes de literatura independientes (Gasiunas et al. 2020, n=79; Wei et al. 2022, n=23) sin solapamiento de PID.
- Condicionamiento por familia: la inferencia acepta un `family_id` para seleccionar el contexto de familia de Cas9.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües de lenguaje natural (no es un modelo conversacional).

## Casos de uso

- Diseño de editores CRISPR con PAM restringido: dado un Cas9 candidato, predecir su perfil PAM para descartar variantes con baja especificidad antes de ensayos húmedos, reduciendo costes experimentales.
- Priorización de variantes de Cas9 en bibliotecas de ingeniería dirigida: usar la distribución PAM predicha para ordenar candidatos por potencial de reconocimiento de PAM diana.
- Análisis de especificidad off-target: comparar la preferencia PAM predicha con la del PAM diana para estimar riesgo de edición no deseada.
- Anotación funcional de dominios PID desconocidos: aplicar el modelo a secuencias de Cas9 sin caracterizar para inferir su repertorio PAM.
- Investigación en arquitecturas eficientes: servir como referencia reproducible (14 checkpoints) para estudiar LoRA full-depth, MoE y LNN en tareas biológicas.
- Filtrado en pipelines de metagenómica: procesar lotes de secuencias Cas9 candidatas (22,19 seq/s en bf16) para identificar sistemas con PAM compatibles con objetivos concretos.
- Benchmarking de calibración: usar la calibración endógena de confianza para seleccionar predicciones fiables en entornos de alto rendimiento.

## Benchmarks y rendimiento

Resultados reportados por el autor en el benchmark `_nolit` de Cas9 Tipo II (datos de la model card):

| Modelo | Params entrenables | GPU-horas | VAL n=1575 AugCos ↑ | LIT n=111 AugCos ↑ | LIT n=105 AugCos ↑ | LIT ExactAcc ↑ | LIT JS ↓ | LIT InfoKL ↓ |
|---|---|---|---|---|---|---|---|---|
| Profluent oficial 650M (`cas9_pid_nolit`) | 650,00M (100%) | — | — | 0,7381 | 0,7365 | 30,63% | 0,0675 | 0,2618 |
| C9P Full-33 LoRA + MLP simple (S2) | 23,23M (3,57%) | 7,16 h | 0,7406 | 0,6837 | 0,6806 | 29,73% | 0,0636 | 0,2393 |
| C9P Full-33 LoRA + Hybrid MoE-LNN (S2, flagship) | 48,51M (7,4%) | 8,61 h | 0,7811 | 0,7386 | 0,7387 | 32,43% | 0,0660 | 0,2360 |

Rendimiento de inferencia del flagship: 5,00 s para 111 secuencias (bsz=16), 22,19 seq/s, 1,85 GB en bf16. La comparación C9P vs Profluent en AugCos no alcanza significación estadística (diferencia +0,0005, IC 95% [-0,0240, +0,0250], p=0,964), aunque la reducción de InfoKL es direccional (-9,9%, p=0,115).

## Requisitos de hardware

- VRAM estimada: 1,85 GB en inferencia bf16 para el flagship (según la model card); el backbone ESM2 650M completo en bf16 requiere en torno a 1,3 GB adicionales, por lo que un total de 3-4 GB es realista.
- GPU recomendadas: cualquier GPU con al menos 8 GB; el autor entrenó en una RTX 5060 Ti de 16 GB. Para inferencia basta una RTX 3060/4060 o superior.
- Cabe en GPU de consumo: sí, holgadamente (RTX 3060 12 GB, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo con `transformers` (tokenizer) y `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: 22,19 seq/s en bf16 con bsz=16 en RTX 5060 Ti; 5,00 s para 111 secuencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AugCos LIT n=111 | InfoKL LIT ↓ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| C9P-PAM-MoE-LNN (flagship) | 650M + 48,51M entrenables | 512 | 0,7386 | 0,2360 | MIT | Hugging Face |
| Profluent oficial 650M (`cas9_pid_nolit`) | 650M (full fine-tune) | no disponible | 0,7381 | 0,2618 | no disponible en la información | Referencia del autor |
| C9P Full-33 LoRA + MLP simple (S2) | 650M + 23,23M entrenables | 512 | 0,6837 | 0,2393 | MIT | Hugging Face (checkpoint) |

No se dispone de información sobre otros modelos comparables de predicción PAM en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos de datos: el entrenamiento excluye etiquetas PAM de origen "Literature" y se basa en el CRISPR-Cas Atlas, lo que puede limitar la cobertura de familias de Cas9 poco representadas.
- Riesgo de alucinación: al ser un modelo predictivo, puede generar distribuciones PAM plausibles pero incorrectas para secuencias fuera de distribución; el autor reporta un sesgo de optimismo train-to-OOD de +0,11 a +0,13 en las puntuaciones brutas, corregible con un offset medido en validación (-0,1065).
- Limitación de contexto: máximo 512 residuos de proteína; secuencias Cas9 más largas requieren truncamiento.
- Limitación de idioma: no aplica a texto; solo procesa secuencias de proteínas.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base ESM2 y el dataset de Profluent Bio tienen sus propias condiciones que deben respetarse por separado.
- Caveat para producción: la ventaja frente a Profluent no es estadísticamente significativa en AugCos (p=0,964); la mejora en InfoKL es direccional (p=0,115). No debe interpretarse como superioridad confirmada.
- Dependencia de código externo: el uso requiere importar `model.py` y `build_model` del repositorio GitHub, no es un modelo autónomo de `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/rrnadesu/C9P-PAM-MoE-LNN
- Repositorio GitHub: https://github.com/rRNAdesuwa/C9P
- Modelo base ESM2: https://huggingface.co/facebook/esm2_t33_650M_UR50D
- Dataset de entrenamiento: https://huggingface.co/datasets/Profluent-Bio/protein2pam-training-data
- Trabajo de referencia Profluent Bio (CRISPR-Cas Atlas / Protein2PAM, bioRxiv 2025): no disponible como enlace directo en la información proporcionada.
