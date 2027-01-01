# tsukiymk/MiniCPM5-15B-A2.5B

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso de la serie MiniCPM5, publicado en Hugging Face bajo la cuenta tsukiymk (con model card atribuida al ecosistema OpenBMB). Emplea la arquitectura `minicpm5_moe`, con 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token, orientado a agentes que se ejecutan en dispositivo (telefonos y ordenadores personales).

El modelo resuelve el problema de desplegar agentes generalistas y de programacion en entornos con memoria limitada: segun la model card, alcanza 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con unos 3 GB de uso, gracias a tecnicas de prefetch de expertos. Se distribuye con licencia Apache 2.0, soporta ingles y chino, y esta disenado para encajar en harnesses de agentes como Codex, Claude Code o DeepSeek Harness.

Su relevancia actual radica en la densidad de capacidad: la model card afirma que supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y que obtiene medalla de oro oficial en la Olimpiada China de Matematicas 2026 (123/126) y supera el corte de oro en una autoevaluacion de la IMO 2026 (32 puntos frente a un corte de 29).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts disperso (`minicpm5_moe`, transformer MoE) |
| Parametros totales | 15.000 millones (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | Aproximadamente 2.500 millones (segun el nombre del modelo) |
| Longitud de contexto | no disponible (la model card incluye la etiqueta "long-context" sin cifra concreta) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tamano del repositorio | 30,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos dispersa de la familia MiniCPM5. Con 15.000 millones de parametros totales y unos 2.500 millones activos por token, la razon de activacion es aproximadamente 1/6, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La model card menciona que construye sobre "LES 1.0" e introduce un entrenamiento nativo de enrutamiento con prefetch ("native prefetch-routing training"), que mejora la precision de prediccion del prefetch de expertos en torno a un 11 % de media. Esa tecnica permite precargar los expertos antes de necesitarlos, lo que explica el rendimiento en dispositivos con memoria limitada.

Los datos de entrenamiento provienen de conjuntos del ecosistema OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de conjuntos especificos de SFT de agentes y de RL indica fases de ajuste supervisado orientadas a agentes y una etapa de aprendizaje por refuerzo posterior; la model card no detalla el numero de tokens de entrenamiento ni el algoritmo concreto de RL (por ejemplo, RLHF o DPO). Se citan dos articulos en arXiv como referencias tecnicas: 2506.07900 (MiniCPM Tech Report) y 2602.09003.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico de nivel competitivo: medalla de oro oficial en la CMO 2026 (123/126) y 32 puntos en autoevaluacion de la IMO 2026, por encima del corte de oro de 29.
- Capacidades de agente de proposito general y de agente de programacion ("work-agent" y "coding-agent").
- Soporte de tool calling / function calling, segun las etiquetas y la descripcion de la model card.
- Compatibilidad con harnesses de agentes: Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Ejecucion local en dispositivo (telefonos y PC) con servicios de agente que mantienen los datos privados en el propio dispositivo.
- Contexto largo (etiqueta "long-context"), sin cifra concreta publicada.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agentes de programacion en local: el modelo puede integrarse en harnesses como Claude Code o Codex para asistir en edicion de codigo y tareas multi-paso sin enviar el codigo a la nube, lo que es adecuado para entornos con requisitos de privacidad.
- Asistente personal en movil: con unos 3 GB de memoria y 30 tokens/s en un iPhone 18 Pro Max, puede gestionar conversaciones multi-turno y llamadas a herramientas del sistema operativo directamente en el dispositivo.
- Atencion al cliente con datos sensibles: al ejecutarse en el dispositivo del usuario o en un servidor local, permite tratar conversaciones con informacion personal sin salida a terceros, apoyandose en el soporte de tool calling para consultar sistemas internos.
- Resolucion de problemas matematicos y tutoria: su rendimiento verificado en CMO 2026 lo hace apto para asistencia en problemas de competicion y explicaciones paso a paso, con la cautela de verificar los resultados.
- Automatizacion de flujos de trabajo en PC: como work-agent, puede encadenar llamadas a herramientas en tareas de oficina (correo, calendario, documentos) ejecutandose en el equipo del usuario.
- Despliegue en edge AI con memoria restringida: el prefetch de expertos y la activacion de 2.500 millones de parametros permiten servir el modelo en dispositivos con pocos gigabytes de RAM, donde un modelo denso de 15.000 millones no cabria.
- Prototipado de agentes multi-paso: la combinacion de SFT de agentes (UltraData-SFT-Agent-2609) y RL (UltraData-RL-2609) lo hace util para experimentar con razonamiento multi-paso y uso de herramientas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | MiniCPM5-15B-A2.5B | Referencia indicada en la model card |
|---|---|---|
| AA-Index | 11 (primero entre modelos de menos de 20B) | no disponible |
| CMO 2026 | 123/126 (medalla de oro oficial) | no disponible |
| IMO 2026 (autoevaluacion) | 32 (corte de oro: 29) | no disponible |
| Capacidad global | Supera a Qwen3.6-35B-A3B | Qwen3.6-35B-A3B (35B totales, 3B activos) |
| Radar de capacidades | Comparado con Qwen3.6-35B-A3B, Qwen3.5-35B-A3B, Gemma-4-26B-A4B-it, LFM2.5-24B-A2B y Nemotron-Lightning-30B-A3B | Valores numericos no disponibles en el texto |

No se han publicado resultados numericos de MMLU, HumanEval o GSM8K en la informacion disponible. La model card incluye un radar de capacidades por dimension (conocimiento general, matematicas, codigo y seguimiento de instrucciones) con rangos de puntuacion, pero sin cifras legibles en el texto extraido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El alcance del recuento de parametros no esta verificado y no deben inferirse tamanos de pesos; como referencia, la model card cita unos 3 GB de uso de memoria en un iPhone 18 Pro Max con la configuracion que alcanza 30 tokens/s.
- GPU recomendadas: no disponible. La model card solo menciona ejecucion en telefono (iPhone 18 Pro Max) y PC como objetivos de diseno.
- Cabida en GPU de consumo: no disponible; el modelo esta orientado explicitamente a edge AI y on-device, pero no se publican requisitos de VRAM para GPU de escritorio.
- Opciones de despliegue: libreria `transformers` con pesos safetensors; la model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restricciones de memoria; 30 tokens/s con unos 3 GB de memoria. No hay datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B | 2,5B | no disponible (etiqueta long-context) | AA-Index 11; primero en menos de 20B; CMO 2026 oro | Apache 2.0 | Hugging Face y demo online |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | Referencia superada en capacidad global segun la model card | no disponible | no disponible |
| Qwen3.5-35B-A3B | 35B | 3B | no disponible | Incluido en el radar comparativo, sin valores publicados | no disponible | no disponible |
| Gemma-4-26B-A4B-it | 26B | 4B | no disponible | Incluido en el radar comparativo, sin valores publicados | no disponible | no disponible |
| LFM2.5-24B-A2B | 24B | 2B | no disponible | Incluido en el radar comparativo, sin valores publicados | no disponible | no disponible |
| Nemotron-Lightning-30B-A3B | 30B | 3B | no disponible | Incluido en el radar comparativo, sin valores publicados | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no cuantificado, pero aplicable a cualquier modelo generativo; las afirmaciones sobre su rendimiento en matematicas proceden de evaluaciones del propio autor y requieren verificacion independiente.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- Contexto: la longitud de contexto no se publica con un valor concreto.
- Recuento de parametros: la propia ficha de Hugging Face advierte de que el recuento de parametros no esta verificado; los datos de 15B/A2.5B provienen del nombre del modelo.
- Repositorio sin actividad: 0 descargas y 0 likes en el momento de la consulta, publicado bajo la cuenta tsukiymk y no bajo la organizacion oficial openbmb; conviene verificar la procedencia antes de usarlo en produccion.
- Licencia: Apache 2.0 permite uso comercial, con las obligaciones habituales de atribucion y aviso de cambios.
- Afirmaciones no verificadas: los resultados de IMO 2026 son una autoevaluacion, no oficiales; los datos de velocidad son mediciones del autor en hardware especifico.
- Cifras de cuantizacion y de VRAM no disponibles, lo que impide planificar un despliegue en servidor sin pruebas previas.

## Enlaces

- Hugging Face: https://huggingface.co/tsukiymk/MiniCPM5-15B-A2.5B
- Modelo original del ecosistema en Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Informe tecnico MiniCPM (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Articulo arXiv 2602.09003: https://arxiv.org/abs/2602.09003
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- Repositorio GitHub de OpenBMB/MiniCPM: https://github.com/OpenBMB/MiniCPM
- UltraData (OpenBMB): https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
