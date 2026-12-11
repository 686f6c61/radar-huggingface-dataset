# oguzserdar/nemotron-lightning-verilog-partb

## Resumen

Nemotron 3.5 Lightning Verilog: part B trial candidate es un ajuste fino (fine-tuning) del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B, especializado en la generacion de codigo Verilog para tareas de diseno digital como antirrebote (debounce), deteccion de secuencias (seqdetect) y maquinas de estado aleatorias (randfsm). Lo desarrolla el usuario oguzserdar como candidato de prueba para la competicion White Circle Halo, partiendo del modelo ya enviado nemotron-lightning-verilog-grpo.

El modelo conserva la arquitectura original de Nemotron 3.5 Lightning, un transformer de tipo Mixture of Experts (MoE) con 31.577 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (la designacion 30B-A3B del modelo base). El ajuste se realizo con LoRA de rango 16 sobre una unica GPU H200, primero con SFT y despues con GRPO offline.

Es relevante ahora porque demuestra un flujo de entrenamiento con refuerzo (RL) aplicado a un dominio muy tecnico como la generacion de RTL Verilog, con verificacion funcional mediante el simulador Icarus Verilog. No obstante, se trata de un candidato sin evaluar (unevaluated) y no del modelo oficialmente enviado a la competicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Nemotron H |
| Parametros totales | 31.577.940.288 (31,58 B) |
| Parametros activos | aproximadamente 3 B (designacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16) |
| Idiomas soportados | no disponibles (orientado a codigo Verilog) |
| Licencia | nvidia-open-model-license (licencia del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron 3.5 Lightning 30B-A3B en BF16 (nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16), un transformer MoE de 31,58 B de parametros totales con unos 3 B activos. Sobre la revision 5d918b7c del modelo enviado nemotron-lightning-verilog-grpo se aplicaron dos etapas de ajuste con LoRA de rango 16, ambas ejecutadas con la herramienta Halo sobre una unica GPU H200.

La primera etapa fue un SFT de una epoca (199 pasos) con tasa de aprendizaje 5e-5 sobre 1.958 trazas correctas con modo thinking activado, correspondientes a los tipos de tarea del conjunto de test (debounce, seqdetect, randfsm). Cada traza fue verificada con el simulador Icarus Verilog: se incluyeron pasadas del propio modelo, pasadas de Nemotron 3 Super y Nemotron 3 Ultra (con el razonamiento conservado como etiquetas think) y trazas propias racionalizadas sin referencias a pistas. Todos los elementos se filtraron por deduplicacion funcional contra los conjuntos dev y oficial. La segunda etapa fue un GRPO offline de una epoca (138 pasos) con perdida DAPO, sobre 285 grupos de respuestas del propio modelo de la ronda 1; una pasada puntua 1 mas un termino de longitud entre las pasadas del grupo, todo fallo puntua 0 y los grupos sin ninguna pasada se descartan.

## Capacidades

- Generacion de codigo Verilog para modulos de logica digital, en particular antirrebote, deteccion de secuencias y maquinas de estado finitas.
- Razonamiento en modo thinking (etiquetas think) durante la generacion, segun el formato de las trazas de entrenamiento.
- Ajuste especifico a tareas de sintesis RTL verificables mediante simulacion (Icarus Verilog).
- Capacidades heredadas del modelo base Nemotron 3.5 Lightning 30B-A3B (generacion de texto, codigo y razonamiento general), aunque no documentadas en esta ficha.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el ajuste esta orientado a codigo Verilog.

## Casos de uso

- Generacion de modulos Verilog para antirrebote de senales: el modelo produce implementaciones de debounce a partir de una especificacion, aprovechando el ajuste especifico sobre trazas verificadas con Icarus Verilog.
- Deteccion de secuencias en diseno digital: genera maquinas de estados que reconocen patrones de bits, tarea incluida en el conjunto de entrenamiento (seqdetect).
- Maquinas de estado finitas aleatorias (randfsm): sintesis de FSM a partir de descripciones funcionales, adecuada para prototipado rapido de controladores.
- Asistencia en flujos de diseno RTL: integracion como generador de borradores de codigo que un ingeniero revisa y valida con simulacion antes de sintesis.
- Generacion de testbenches y estimulos de verificacion: el modelo puede producir codigo de prueba en Verilog para validar los modulos generados.
- Experimentacion en investigacion sobre RL aplicado a dominios tecnicos: sirve como referencia de un pipeline SFT + GRPO con verificacion funcional para generar codigo de hardware.
- Docencia y aprendizaje de Verilog: generacion de ejemplos comentados de FSM y logica secuencial para materiales formativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una puntuacion oficial de 99,3 frente a 86,0 del modelo base para el modelo enviado (nemotron-lightning-verilog-grpo), pero este repositorio es un candidato sin evaluar y no incluye metricas propias.

## Requisitos de hardware

- VRAM estimada: los pesos en safetensors ocupan 63,2 GB en el repositorio, lo que corresponde a BF16 para 31,58 B de parametros; la inferencia en BF16 requiere aproximadamente 64 GB de VRAM solo para pesos, mas memoria para cache KV y activaciones.
- GPU recomendadas: H200 (usada en el entrenamiento), H100 de 80 GB, A100 de 80 GB. Una A100 de 40 GB o una RTX 4090 de 24 GB no admiten el modelo en BF16 sin cuantizacion.
- Cabe en GPU de consumo: no en BF16; seria necesaria cuantizacion (por ejemplo, 4 bits) para acercarse a los 24 GB de una RTX 4090, aunque no se documentan versiones cuantizadas.
- Opciones de despliegue: vLLM o TGI para servidores con suficiente VRAM; llama.cpp u Ollama solo si se generan cuantizaciones GGUF, no disponibles en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oguzserdar/nemotron-lightning-verilog-partb | 31,58 B (MoE, ~3 B activos) | no disponible | Verilog (candidato sin evaluar) | nvidia-open-model-license | Hugging Face |
| oguzserdar/nemotron-lightning-verilog-grpo | 31,58 B (MoE, ~3 B activos) | no disponible | Verilog (modelo enviado, 99,3 oficial) | nvidia-open-model-license | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,58 B (MoE, ~3 B activos) | no disponible | Proposito general | nvidia-open-model-license | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, salvo la mencion de la puntuacion del modelo enviado frente al base.

## Limitaciones y advertencias

- Es un candidato de prueba sin evaluar (unevaluated); puede obtener peores resultados que el modelo enviado y su puntuacion se reportara en el writeup de la competicion.
- El ajuste esta limitado a tres tipos de tarea (debounce, seqdetect, randfsm); su generalizacion a otros problemas de Verilog no esta documentada.
- Riesgo de alucinacion en codigo generado: el propio pipeline de entrenamiento exige verificacion con Icarus Verilog, lo que indica que las salidas no son fiables sin simulacion.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles; el entrenamiento se realizo sobre trazas en ingles/Verilog y no se documentan capacidades multilingues.
- Restricciones de licencia: se aplica la nvidia-open-model-license del modelo base; es necesario revisar sus terminos para uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-10; no hay evidencia de validacion por parte de la comunidad.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oguzserdar/nemotron-lightning-verilog-partb
- Modelo enviado (base de este candidato): https://huggingface.co/oguzserdar/nemotron-lightning-verilog-grpo
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
