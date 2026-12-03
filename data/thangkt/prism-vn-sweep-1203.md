# thangkt/prism-vn-sweep-1203

## Resumen

PRISM Vietnam sweep 1203 es un checkpoint de investigación publicado por el usuario thangkt en Hugging Face, asociado a una campaña de búsqueda de hiperparámetros (aproximadamente 50 experimentos) del modelo PRISM (Kim & Song, IJCAI-26) aplicado a datos bursátiles de Vietnam. No se trata de un modelo de lenguaje, sino de un artefacto de investigación que contiene pesos, métricas y registros de entrenamiento para la predicción de retornos accionarios a cinco sesiones (etiqueta RET_5D) sobre el universo VNAllShare.

El objetivo declarado es corregir el bajo rendimiento del PRISM original, cuyos parámetros por defecto (calibrados para CSI300) alcanzan un RankIC de test de 0,079 frente a 0,087 de MASTER y 0,089 de CatBoost sobre los mismos datos. La campaña explora dos familias de parámetros: los del predictor (stage 2) y los del codificador VQ-VAE (stage 1). El repositorio ocupa 3,7 GB y no incluye pipeline, licencia ni idiomas declarados.

La relevancia es acotada: es material reproducible de ablación para investigadores en finanzas cuantitativas, no un modelo listo para producción ni un modelo generativo. El mejor resultado reportado en la información disponible es un RankIC de test medio de 0,0852 con `A08_dm32` (d_model 32), aunque la mayoría de configuraciones se han evaluado con solo dos semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida en dos etapas: stage 1 VQ-VAE (codificador de secuencias de 20 sesiones); stage 2 predictor con convolución temporal, transformer entre acciones y MoE por regímenes de mercado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el MoE opera con 2 expertos en la configuración base; se prueban 4 y 8) |
| Longitud de contexto | ventana de 20 sesiones por acción |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | checkpoints de PyTorch (`.ckpt`), según rutas citadas en la model card |

## Arquitectura y entrenamiento

PRISM se estructura en dos etapas. La etapa 1 es un VQ-VAE que codifica la secuencia de 20 sesiones de cada acción y la asigna a uno de los K códigos del codebook (512 en la configuración base). La etapa 2 es un predictor compuesto por convoluciones temporales, un transformer que modela relaciones entre acciones y una capa MoE con expertos asociados a regímenes de mercado; utiliza los códigos del codebook para predecir el retorno a cinco sesiones. La campaña ajusta por separado los parámetros de cada etapa mediante Hydra sobre `configs/config_vn.yaml`, rama `trung/research`.

Los datos son el universo VNAllShare con frecuencia diaria, 158 factores Alpha158 más 13 factores JKP, etiqueta RET_5D y ventana de 20 sesiones. La partición es train de julio de 2014 a 2021, validación 2022-2023 y test 2024-2025. La selección de checkpoint usa el mayor RankIC de validación con parada temprana de paciencia 10, y la selección de hiperparámetros se hace sobre validación, reservando test solo para contraste. No se documentan tokens de entrenamiento ni fases de RLHF o DPO, al no ser un modelo de lenguaje. Las innovaciones exploradas incluyen pérdida de ranking por pares, ajuste del peso auxiliar de balanceo de expertos MoE, reducción del tamaño del codebook y variantes del tamaño del encoder.

## Capacidades

- Predicción de retornos accionarios a cinco sesiones sobre el universo VNAllShare, expresada como ranking transversal (RankIC).
- Codificación discreta de secuencias de 20 sesiones mediante codebook VQ-VAE, con posibilidad de agrupar acciones por comportamiento.
- Modelado de dependencias entre acciones mediante transformer y de regímenes de mercado mediante mezcla de expertos.
- Reproducción de ablaciones: cada experimento documenta el parámetro modificado, el valor original, el nuevo, la justificación y las semillas ejecutadas.
- Evaluación con dos semillas por configuración (semillas 0 y 1), con advertencia explícita de que la varianza del RankIC entre semillas ronda ±0,01.
- No soporta tool calling, agentes, generación de texto, visión, audio ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Investigación en factores cuantitativos: servir de base reproducible para estudiar cómo afectan el tamaño del codebook o el número de expertos MoE al RankIC en mercados emergentes, partiendo de los registros ya publicados.
- Replicación de ablaciones: el repositorio permite reejecutar configuraciones concretas (por ejemplo `B02_K256` o `A08_dm32`) y contrastar los valores de validación y test reportados.
- Selección de arquitectura para señales de renta variable vietnamita: comparar el predictor PRISM con alternativas como MASTER o CatBoost usando la misma partición temporal y el mismo conjunto de factores.
- Estudio de agrupamiento por codebook: analizar si reducir K de 512 a 256 mejora la cohesión de los códigos y la señal predictiva, dado que con 512 códigos y unas 290 acciones diarias cada código agrupa solo una o dos acciones.
- Análisis de regímenes de mercado: evaluar si aumentar los expertos MoE de 2 a 4 u 8 aporta diversidad útil o solo incrementa la varianza, con los datos de validación ya disponibles.
- Docencia y formación en ML financiero: usar la estructura de dos etapas y los registros de experimentos como caso práctico de diseño de ablaciones y control de fuga de información entre validación y test.

## Benchmarks y rendimiento

Resultados de RankIC reportados en la model card (media de las semillas 0 y 1). La configuración base se ejecutó sin semillas adicionales registradas en la tabla.

| Configuracion | Val RankIC | Test RankIC |
|---|---|---|
| PRISM original (parámetros de autor, 5 semillas) | no disponible | 0,079 |
| MASTER (referencia) | no disponible | 0,087 |
| CatBoost (referencia) | no disponible | 0,089 |
| A00_base | 0,0916 | 0,0760 |
| A02_lr3e-4 | 0,0937 | 0,0764 |
| A03_rank0.5 | 0,0892 | 0,0772 |
| A06_aux0.1 | 0,1006 | 0,0784 |
| A08_dm32 | 0,0959 | 0,0852 |
| A11_ne8 | 0,0869 | 0,0789 |
| B01_K128 | 0,0939 | 0,0821 |
| B02_K256 | 0,0940 | 0,0825 |
| B11_h64 | 0,0960 | 0,0828 |
| B12_emb64 | 0,0892 | 0,0814 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (3,7 GB) incluye checkpoints y registros, no solo pesos del predictor.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño reducido de los modelos (d_model entre 32 y 128, hidden_size de encoder entre 64 y 128) es plausible que quepan en GPU de consumo, pero no se confirma.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el flujo previsto es la ejecución del código de investigación con Hydra y checkpoints de PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | RankIC test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRISM Vietnam sweep 1203 | VQ-VAE + transformer + MoE | 20 sesiones | 0,0760–0,0852 según configuración | no disponible | Hugging Face (thangkt/prism-vn-sweep-1203) |
| PRISM original (Kim & Song, IJCAI-26) | VQ-VAE + transformer + MoE | 20 sesiones | 0,079 | no disponible | código en rama `trung/research` |
| MASTER | no disponible | no disponible | 0,087 | no disponible | no disponible |
| CatBoost | Gradient boosting | no aplica | 0,089 | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones; cualquier uso conversacional es inválido.
- Los resultados se basan en dos semillas por configuración y la propia model card advierte una oscilación del RankIC de validación de ±0,01 entre semillas y épocas, por lo que las diferencias entre configuraciones pueden no ser significativas.
- La selección de hiperparámetros se hizo sobre validación; el test solo se usó para contraste, pero la repetición de aproximadamente 50 experimentos introduce riesgo de sobreajuste al conjunto de validación.
- El mejor resultado de test (0,0852 con `A08_dm32`) sigue por debajo de MASTER (0,087) y CatBoost (0,089) en la misma partición, según los datos del autor.
- El codebook base con 512 códigos apenas agrupa acciones (una o dos por código con unas 290 acciones diarias), lo que limita la utilidad de la representación discreta.
- El modelo es débil en el decil inferior de puntuaciones, motivación de las pruebas con pérdida de ranking; `A04_rank2` degrada drásticamente el resultado (0,0279 de test).
- Licencia no declarada: no se puede asumir uso comercial permitido.
- Sesgos conocidos: no documentados; al operar sobre un único mercado y periodo (2014-2025) el riesgo de deriva de régimen es alto.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de señal espuria y de sobreajuste a factores históricos.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thangkt/prism-vn-sweep-1203
- Paper de referencia: PRISM, Kim & Song, IJCAI-26 (no se proporciona URL directa en la información disponible)
- Código: rama `trung/research`, configuración `configs/config_vn.yaml` (repositorio no enlazado en la información disponible)
