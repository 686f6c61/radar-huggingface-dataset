# potm123/qwen3-1.5b-fmpc-finances-locales-gguf

## Resumen

qwen3-1.5b-fmpc-finances-locales-gguf es una conversion al formato GGUF del modelo POCMAKER/qwen3-1.5b-fmpc-finances-locales, un ajuste fino mediante LoRA sobre Qwen/Qwen3-1.7B. El autor de la conversion es el usuario potm123 de Hugging Face. El modelo esta pensado para tareas de finanzas locales, segun indica su nombre, aunque la model card no detalla el dataset de entrenamiento ni el alcance exacto de la especializacion.

El modelo base, Qwen3-1.7B, es un transformer denso de la familia Qwen3 desarrollada por Alibaba. El ajuste fino se realizo con la libreria TRL mediante SFT (supervised fine-tuning). La version publicada aqui es unicamente la conversion cuantizada a GGUF para su uso con llama.cpp y Ollama, con cuatro niveles de cuantizacion disponibles (F16, Q8_0, Q5_K_M y Q4_K_M).

Su relevancia practica es limitada por el momento: el repositorio no registra descargas ni interacciones, la licencia no esta declarada y la model card es muy escasa. Resulta util como ejemplo de pipeline de ajuste fino y cuantizacion sobre un modelo pequeno, y potencialmente para prototipos de dominio financiero en espanol, pero no es un modelo validado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 2.031.739.904 (segun safetensors del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | no disponible (el nombre sugiere espanol para "locales") |
| Licencia | no disponible |
| Formato de pesos | GGUF (tambien existen pesos safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso decoder-only de aproximadamente 2.000 millones de parametros. Sobre esa base se aplico un ajuste fino supervisado (SFT) con TRL, segun las etiquetas del repositorio, y posteriormente se convirtio a GGUF para inferencia con llama.cpp. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO adicionales.

La innovacion tecnica de este repositorio es fundamentalmente operativa: ofrece el modelo en cuatro niveles de cuantizacion que cubren desde precision completa (F16) hasta 4 bits (Q4_K_M, recomendada por el autor), lo que permite desplegarlo en hardware modesto. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-1.7B.
- Especializacion declarada en finanzas locales, aunque sin documentacion del alcance real.
- Razonamiento y respuesta multi-turno propias de la familia Qwen3.
- Soporte de tool calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no documentadas; el nombre sugiere uso en espanol.
- Modo thinking: el modelo base Qwen3 lo incorpora, pero no se confirma que se conserve tras el ajuste fino.

## Casos de uso

- Prototipado de asistentes financieros en espanol: el ajuste fino sobre un modelo pequeno permite experimentar con respuestas de dominio financiero en local, sin depender de APIs externas, usando el fichero Q4_K_M en Ollama.
- Consultas sobre normativa y productos financieros locales: si el dataset de ajuste cubre ese dominio, el modelo puede responder preguntas frecuentes con baja latencia en CPU o GPU de gama baja.
- Educacion financiera basica: generacion de explicaciones sencillas sobre conceptos financieros para entornos de formacion, con la ventaja de ejecutarse en un portatil.
- Clasificacion y extraccion de entidades en textos financieros: uso como componente en pipelines de procesamiento de documentos, aprovechando su tamano reducido para procesar lotes en hardware limitado.
- Chatbot de atencion al cliente de una entidad financiera local: despliegue con llama.cpp u Ollama en infraestructura propia para conversaciones de alcance acotado, siempre con supervision humana.
- Evaluacion comparativa de tecnicas de ajuste fino: util como referencia para estudiar el efecto de LoRA + SFT + cuantizacion GGUF sobre un modelo base conocido como Qwen3-1.7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa aproximadamente 1,1-1,3 GB; Q8_0 en torno a 2 GB; F16 alrededor de 4 GB. El repositorio completo pesa 9,0 GB.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, Apple Silicon con memoria unificada).
- Opciones de despliegue: llama.cpp, Ollama (instrucciones incluidas en la model card), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qwen3-1.5b-fmpc-finances-locales-gguf | ~2,03 B | no disponible | no disponible | GGUF | Ajuste fino financiero no documentado |
| Qwen/Qwen3-1.7B | ~2,03 B | no disponible | no disponible en esta ficha | safetensors | Modelo base generalista de Alibaba |
| Qwen2.5-1.5B-Instruct | ~1,5 B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 (segun documentacion publica) | safetensors, GGUF | Alternativa generalista pequena y bien documentada |

La comparativa con Qwen2.5-1.5B-Instruct se basa en datos publicos del modelo original; conviene verificar la licencia y el contexto exactos en la model card oficial antes de usarlo en produccion.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Model card muy escasa: sin dataset, sin evaluacion y sin idiomas confirmados, el comportamiento real es impredecible.
- Riesgo de alucinacion elevado por el tamano reducido del modelo y la falta de evaluacion.
- El ajuste fino sobre un dominio concreto puede degradar capacidades generales del modelo base.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de calidad.
- El nombre del repositorio ("1.5b") no coincide con el tamano real del modelo base (1.7B); conviene verificar los pesos antes de desplegar.
- No se confirma la conservacion del modo thinking ni de tool calling del modelo base tras el ajuste.
- Uso en produccion financiera desaconsejado sin evaluacion propia y supervision humana.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/potm123/qwen3-1.5b-fmpc-finances-locales-gguf
- Modelo original ajustado: https://huggingface.co/POCMAKER/qwen3-1.5b-fmpc-finances-locales
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
