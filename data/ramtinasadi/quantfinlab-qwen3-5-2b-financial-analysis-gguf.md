# ramtinasadi/Quantfinlab-Qwen3.5-2B-Financial-Analysis-GGUF

## Resumen

Quantfinlab-Qwen3.5-2B-Financial-Analysis-GGUF es una adaptacion especializada en analisis financiero del modelo base Qwen/Qwen3.5-2B, desarrollada por ramtinasadi dentro del proyecto Quantitative Finance Lab. Se distribuye unicamente como archivo GGUF Q4_K_M para inferencia local con llama.cpp, y su proposito declarado es el analisis financiero fundamentado en evidencia (SEC filings, publicaciones macroeconomicas, sintesis de mercado y cross-asset) en lugar de la respuesta generica a preguntas financieras.

El modelo conserva la arquitectura del Qwen3.5-2B original (1.942.653.248 parametros totales) y se ha afinado mediante LoRA de 16 bits sobre las proyecciones de atencion y MLP de la torre de lenguaje, con las capas de vision congeladas. La adaptacion supervisada se centro en cinco familias de tareas: analisis de eventos financieros, analisis de cambios en filings de la SEC, interpretacion de publicaciones macroeconomicas, reconciliacion de evidencia y sintesis de mercado.

Su relevancia actual radica en el enfoque de separacion entre computo determinista y sintesis por lenguaje natural: el modelo no memoriza datos financieros corrientes, sino que interpreta evidencia recuperada y calculada externamente (point-in-time) y devuelve un analisis estructurado con conclusion, evaluacion de materialidad, afirmaciones vinculadas a evidencia y grado de incertidumbre explicito. Es un modelo pequeno (2B) pensado para ejecucion local y para integrarse en un pipeline con validacion posterior de la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de Qwen/Qwen3.5-2B); incluye capas de vision congeladas durante el ajuste |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (contexto de entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo); el modelo base admite otras, no disponibles aqui |
| Idiomas soportados | Ingles (unico idioma declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M); existe un adaptador LoRA en repo separado |
| Tamano del repositorio | 1,3 GB |
| Metodo de ajuste | LoRA 16 bits, rango 16, alpha 16, dropout 0, 2 epocas, LR 5e-5, seed 3407 |
| Objetivo de entrenamiento | Completion-only sobre tokens del asistente |

## Arquitectura y entrenamiento

El modelo parte de una revision fijada del Qwen3.5-2B (revision `15852e8c16360a2fea060d615a32b45270f8a8fc`) y aplica un ajuste LoRA en precision de 16 bits sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de la torre de lenguaje. Las capas de vision quedaron congeladas, por lo que el ajuste es puramente textual. El entrenamiento uso un contexto de 8.192 tokens, batch por dispositivo de 1 con acumulacion de gradientes de 8, dos epocas y una tasa de aprendizaje de 5e-5.

El dataset de entrenamiento es un conjunto revisado y congelado de ejemplos de analisis financiero, con comprobaciones point-in-time para garantizar que la evidencia estuviera disponible en la fecha de corte de cada analisis. La validacion se realizo estrictamente sobre periodos posteriores al entrenamiento y el notebook de entrenamiento incluye comprobaciones de fuga de datos cruzando identificadores de ejemplo, de evento o grupo, de fuente y hashes de fuente. Tras el ajuste, el adaptador se fusiono con la revision exacta del modelo base, se convirtio a GGUF F16 y se cuantizo con una version fijada de llama.cpp hasta Q4_K_M.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La innovacion principal no es arquitectonica sino de flujo de trabajo: el modelo esta disenado para operar dentro de un pipeline donde la recuperacion lexica, el filtrado point-in-time y los calculos cuantitativos se realizan fuera del modelo, y la salida se valida a posteriori (estructura, referencias a evidencia, trazabilidad numerica, marcas temporales y afirmaciones no soportadas).

## Capacidades

- Analisis de eventos financieros: identificacion de que ocurrio, que cambio, su materialidad, por que importa y que evidencia sostiene la conclusion.
- Analisis de cambios en filings de la SEC: comparacion de revelaciones entre presentaciones y deteccion de cambios materiales en factores de riesgo, liquidez, deuda, desempeno operativo, capex y contingencias.
- Interpretacion de publicaciones macroeconomicas: lectura de releases oficiales en contexto de valores previos, revisiones, tendencias recientes y contexto de mercado suministrado.
- Reconciliacion de evidencia: combinacion de multiples extractos de fuentes distinguiendo hechos directos, interpretacion y incertidumbre.
- Sintesis de mercado y cross-asset: conexion de medidas de mercado, tipos, riesgo, volatilidad, credito y macro sin tratar la correlacion como prueba de causalidad.
- Salida estructurada: conclusion, evaluacion de materialidad, afirmaciones vinculadas a evidencia, que cambio, por que importa e incertidumbre explicita.
- Generacion de texto conversacional en ingles (pipeline text-generation).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el flujo multi-paso se delega en el pipeline externo.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): las capas de vision existen en el modelo base pero quedaron congeladas; no se declara uso de vision en esta adaptacion.

## Casos de uso

- Analisis de cambios en filings de la SEC: el modelo recibe extractos de dos presentaciones (10-K, 10-Q, 8-K) y devuelve un analisis estructurado de cambios materiales en factores de riesgo, liquidez y deuda, con cada afirmacion vinculada al extracto que la sostiene. Es adecuado porque fue entrenado especificamente para comparar revelaciones y separar hechos de interpretacion.
- Interpretacion de releases macroeconomicos: dado un comunicado oficial junto con valores previos, revisiones y contexto de mercado calculado externamente, el modelo produce una lectura del dato con evaluacion de materialidad y nivel de incertidumbre. Encaja en flujos de research macro que necesitan resumenes auditables.
- Reconciliacion de evidencia multi-fuente: en tareas de due diligence o research, se le suministran extractos de varias fuentes y el modelo distingue hechos directos, inferencias y puntos no resueltos, lo que facilita la revision humana posterior.
- Sintesis cross-asset para mesas de trading: el modelo conecta medidas de tipos, volatilidad, credito y condiciones financieras calculadas por el sistema Quantfinlab y redacta una sintesis con advertencias explicitas sobre causalidad, util como borrador previo a la revision del analista.
- Generacion de informes financieros estructurados en pipelines automatizados: al devolver un esquema fijo (conclusion, materialidad, evidencia, incertidumbre), la salida puede validarse programaticamente y rechazarse si no supera los chequeos de trazabilidad numerica y marcas temporales.
- Analisis local y privado de documentos sensibles: al ejecutarse como GGUF Q4_K_M de aproximadamente 1,3 GB con llama.cpp, puede desplegarse en estaciones de trabajo sin enviar documentos confidenciales a servicios externos, lo que resulta relevante para equipos con restricciones de confidencialidad.
- Educacion y prototipado en finanzas cuantitativas: el notebook de entrenamiento y el pipeline del proyecto permiten reproducir el flujo completo (recuperacion, contexto calculado, sintesis y validacion) como material didactico o base para adaptaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 1,3 GB; con overhead de contexto (8.192 tokens) la inferencia tipica requiere del orden de 2 a 3 GB de memoria, aunque esta cifra no se documenta en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo es apto para GPU de consumo con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: si, por el tamano del archivo cuantizado; modelos concretos no disponibles.
- Opciones de despliegue: llama.cpp (formato nativo del repo); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla. Otras opciones (vLLM, Ollama, TGI) no estan documentadas para este repo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Quantfinlab-Qwen3.5-2B-Financial-Analysis-GGUF | 1,94B | 8.192 (entrenamiento) | Analisis financiero fundamentado en evidencia | Apache 2.0 | GGUF Q4_K_M |
| Qwen/Qwen3.5-2B (base) | 1,94B | no disponible | Proposito general, multimodal (vision congelada aqui) | Apache 2.0 | safetensors y derivados |
| Alternativas financieras de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables especificos en la informacion proporcionada; la comparacion se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Solo ingles: la model card declara unicamente el idioma ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: el modelo no memoriza datos financieros corrientes y depende de la evidencia suministrada en tiempo de ejecucion; sin el pipeline de recuperacion y validacion, puede generar afirmaciones no soportadas.
- Dependencia del pipeline: el diseno asume recuperacion lexica, filtrado point-in-time, contexto cuantitativo calculado externamente y validacion posterior; usarlo de forma aislada degrada la calidad y la trazabilidad.
- Contexto limitado: 8.192 tokens de entrenamiento, insuficiente para documentos completos; requiere troceado y seleccion de extractos.
- Unica cuantizacion publicada: solo Q4_K_M en este repositorio; la perdida de precision frente a F16 no esta cuantificada en la informacion disponible.
- Capas de vision congeladas: no debe esperarse capacidad visual funcional en esta adaptacion.
- Datos de entrenamiento no detallados: no se publica el volumen de tokens, la composicion del dataset ni si hubo RLHF o DPO, lo que limita la evaluacion independiente.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la exactitud del analisis financiero; no debe usarse como asesoramiento financiero sin supervision humana.
- Madurez: repositorio con 146 descargas y 1 like en la fecha de consulta; ecosistema de validacion externa limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ramtinasadi/Quantfinlab-Qwen3.5-2B-Financial-Analysis-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaptador LoRA: https://huggingface.co/ramtinasadi/Quantfinlab-Qwen3.5-2B-Financial-Analysis-LoRA
- Notebook del pipeline (Project 24): https://ramtin-asadi.github.io/Quantitative-Finance-Lab/notebooks/24_financial_analysis_with_llm.html
- Repositorio Quantitative Finance Lab: https://github.com/ramtin-asadi/Quantitative-Finance-Lab
- Notebook de entrenamiento LoRA: https://github.com/ramtin-asadi/Quantitative-Finance-Lab/blob/main/models/qwen_train_lora.ipynb
- Notebook de entrenamiento en Colab: https://colab.research.google.com/github/ramtin-asadi/Quantitative-Finance-Lab/blob/main/models/qwen_train_lora.ipynb
