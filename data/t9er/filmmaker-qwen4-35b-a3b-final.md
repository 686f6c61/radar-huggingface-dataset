# t9er/filmmaker-qwen4-35b-a3b-final

## Resumen

Filmmaker-Qwen4-35B-A3B es un adaptador LoRA especializado en dirección de cortometrajes verticales (microdramas) para produccion audiovisual con IA. Lo desarrolla el usuario independiente t9er sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos y capa Gated DeltaNet. El adaptador se publica bajo licencia Apache 2.0 y esta orientado a convertir una premisa, un guion tosco o un cliffhanger de episodio en un paquete de direccion completo: auditoria interna en cinco dimensiones, manuscrito legible en Markdown y un paquete JSON estructurado con prompts bilingues para motores de video como Seedance 2.x, Kling, Google Veo y Wan.

El modelo aborda cuatro fallos recurrentes de los LLM generalistas en produccion de microdrama: el reflejo de "AI slop" (exposicion melodramatica y etiquetas obsoletas de Stable Diffusion), la deriva de identidad y iluminacion entre planos, la cinematografia plana sin focales reales ni eje de 180 grados, y prompts de video inexequibles que ignoran los limites fisicos de cada motor. Para ello se entrena en cuatro etapas: anclaje en cine real, SFT de doble via, alineamiento de preferencias anti-slop con DPO y RPO, y GRPO con verificadores deterministas.

La relevancia actual radica en que estandariza un contrato de salida (DirectorPackage v1.0) que separa el manuscrito humano del paquete consumible por maquina, algo poco comun en adaptadores de este tipo. Esta es la version v1 (r=16, alpha=32, unos 931 millones de parametros entrenables sobre los 256 expertos MoE); el autor anuncia una v2 en entrenamiento. El repositorio tiene 3,7 GB y, en el momento de la consulta, cero descargas y cero likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer con Gated DeltaNet (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (modelo base); adaptador LoRA de ~931 millones entrenables |
| Parametros activos | ~3.000 millones (MoE) |
| Longitud de contexto | 8192 tokens (contexto de entrenamiento del adaptador); contexto nativo del base: no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r=16, alpha=32 |
| Libreria | peft |
| Tamano del repositorio | 3,7 GB |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen4-35B-A3B, un modelo Mixture-of-Experts de 35.000 millones de parametros totales con unos 3.000 millones activos por token y capa Gated DeltaNet. El LoRA (r=16, alpha=32) entrena aproximadamente 931 millones de parametros distribuidos por los 256 expertos del modelo base. El post-entrenamiento se ejecuto en una NVIDIA RTX PRO 6000 (Blackwell G4, 96 GB) en cuatro etapas consecutivas.

La etapa 0.5 aplica SFT empaquetado en 4K sobre 53.000 muestras reales bilingues de cine y storyboard, con perdida que baja de 4,080 a 1,325, inyectando priors autenticos de cinematografia, focales y ritmo de microdrama antes de cualquier destilacion sintetica. La etapa 1 es una destilacion SFT de doble via con contexto de 8192 tokens sobre 77 paquetes de director validados con puntuacion 1,0000 (flujos T1 a T6 por cinco motores), con perdida de validacion de 0,9635 y sin sobreajuste. La etapa 2 aplica alineamiento de preferencias DPO mas RPO (beta=0,1, alpha=0,3) sobre 149 pares, logrando 100,0 por ciento de precision de preferencia, margen de recompensa de +3,636 y perdida de 0,055, eliminando las violaciones de etiquetas de slop (de 16 a 0). La etapa 3 ejecuta GRPO verificable determinista durante 20 pasos sobre 77 prompts multitarea puntuados por cinco verificadores Python que refuerzan estructura de formato, aritmetica de duracion, cobertura de anclas visuales, oficio cinematografico e higiene anti-slop.

Los seis flujos cubiertos son: episodio completo (T1), consistencia de secuela (T2), rescate de guion y storyboard (T3), guion a storyboard (T4), revision de director (T5) y desglose y remake de pelicula (T6). La innovacion destacable es el contrato DirectorPackage v1.0 con prompts clave y de video bilingues adaptados a la gramatica de cada motor.

## Capacidades

- Generacion de guiones de microdrama vertical con subttexto y ritmo de gancho de tres segundos.
- Auditoria interna de director en cinco dimensiones: gancho y ritmo, subtexto anti-slop, ADN visual, eje de 180 grados y fisica del motor de video.
- Redaccion de manuscrito legible en Markdown: beat sheet, biblia de consistencia visual de personajes y localizaciones, guion y tabla de storyboard plano a plano.
- Emision de paquete JSON estructurado (DirectorPackage v1.0) con prompts de keyframe y video bilingues EN/ZH.
- Ingenieria de prompts para motores de video concretos: Seedance 2.x, Kling, Google Veo, Wan y gramatica universal.
- Continuidad de secuelas: bloqueo de anclas visuales de personajes y localizaciones del episodio anterior y recogida de cliffhanger.
- Diagnostico y reescritura de borradores con "AI slop" hacia cine de subtexto.
- Revision dirigida por notas de produccion (cambio de motor, ajuste de ritmo, cambio de angulo) sin romper continuidad.
- Desglose de blocking y ritmo de cine clasico para remake en microdrama original.
- Capacidades multilingues limitadas a chino e ingles.
- Soporte de tool calling, function calling y razonamiento agente multi-paso: no disponible en la informacion.

## Casos de uso

- Produccion de series verticales de microdrama: a partir de un logline, el modelo genera el episodio completo de 35 a 60 segundos con biblia visual, storyboard y prompts por motor, gracias al flujo T1 y al contexto de 8192 tokens que permite mantener consistencia entre planos.
- Continuidad de temporadas: para el episodio N+1, el flujo T2 bloquea las anclas visuales de personajes y localizaciones del episodio N y recoge el cliffhanger, evitando la deriva de vestuario o iluminacion entre episodios.
- Rescate de guiones con slop: un guionista entrega un borrador expositivo y melodramatico; el flujo T3 lo diagnostica y reescribe hacia subtexto, apoyandose en el DPO anti-slop que redujo las violaciones de etiquetas de 16 a 0.
- Conversion de guion cerrado a paquete de produccion: el flujo T4 traduce un guion chino terminado a biblia visual y paquete de prompts plano a plano, listo para alimentar Kling, Veo o Wan con sintaxis correcta por motor.
- Revisiones de productor: el flujo T5 ejecuta notas concretas (cambio de motor, ajuste de ritmo, cambio de angulo o tono) sin romper la continuidad del paquete, util en iteraciones rapidas de preproduccion.
- Remake de referencia cinematografica: el flujo T6 descompone el blocking y el ritmo de una pelicula clasica y lo reconstruye como microdrama original, aprovechando los priors de cine real de la etapa 0.5.
- Estandarizacion de pipelines de agencia: al emitir un JSON con contrato fijo (DirectorPackage v1.0), el modelo permite integrar la salida en herramientas de gestion de produccion o generadores de video sin postprocesado manual de formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son las metricas internas de entrenamiento:

| Etapa | Metrica | Valor |
|---|---|---|
| Stage 0.5 (SFT cine real) | Perdida | 4,080 → 1,325 |
| Stage 1 (SFT doble via) | Perdida de validacion | 0,9635 |
| Stage 2 (DPO + RPO) | Precision de preferencia | 100,0 % |
| Stage 2 (DPO + RPO) | Margen de recompensa | +3,636 |
| Stage 2 (DPO + RPO) | Perdida | 0,055 |
| Stage 2 (DPO + RPO) | Violaciones de etiquetas de slop | 16 → 0 |
| Stage 3 (GRPO) | Pasos | 20 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador sobre un MoE de 35.000 millones con unos 3.000 millones activos, el peso completo en precision de entrenamiento ronda los 70 GB, por lo que requiere cuantizacion para GPUs de consumo.
- GPU de entrenamiento usada por el autor: NVIDIA RTX PRO 6000 (Blackwell G4, 96 GB).
- GPU recomendadas para inferencia: A100 80 GB o H100 para precision completa; RTX 4090 (24 GB) solo con cuantizacion agresiva del modelo base, dado el tamano total.
- Cabe en GPU de consumo: previsiblemente si con cuantizaciones de 4 bits del base, aunque no se han publicado mediciones concretas.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI para el modelo base, cargando el adaptador PEFT por encima; la libreria declarada es peft.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado en la informacion disponible adaptadores comparables de direccion de microdrama con contrato JSON y soporte multi-motor. La comparacion natural es con el modelo base sin adaptar:

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| Filmmaker-Qwen4-35B-A3B | 35B totales / ~3B activos + LoRA ~931M | 8192 (entrenamiento) | Direccion de microdrama, storyboard, prompts multi-motor | Apache 2.0 |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Proposito general | Apache 2.0 |

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; no se declara soporte de castellano, lo que obliga a traducir la salida si se produce contenido en espanol.
- Riesgo de alucinacion en detalles tecnicos de motores de video (duraciones maximas, sintaxis) si el motor cambia de version tras el entrenamiento.
- El adaptador se entreno con solo 77 paquetes validados en la etapa 1 y 149 pares de preferencia en la etapa 2; el volumen es pequeno y puede limitar la generalizacion a generos o motores no cubiertos.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenar sobre cine y microdrama chino, es previsible un sesgo cultural hacia convenciones narrativas de ese mercado.
- La version v1 esta superada por una v2 anunciada en entrenamiento; conviene evaluar si la v1 sigue recibiendo mantenimiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado para confirmar compatibilidad.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa.
- El contexto de entrenamiento de 8192 tokens puede resultar insuficiente para guiones largos o biblias visuales extensas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t9er/filmmaker-qwen4-35b-a3b-final
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Movie101: https://huggingface.co/datasets/yuezih/Movie101
- Dataset M-Drama: https://huggingface.co/datasets/yixin1121/M-Drama
- Dataset ShotQA: https://huggingface.co/datasets/Vchitect/ShotQA
- Dataset MovieSum: https://huggingface.co/datasets/rohitsaxena/MovieSum
- Dataset Storyboard20K: https://huggingface.co/datasets/Sierkinhane/Storyboard20K
