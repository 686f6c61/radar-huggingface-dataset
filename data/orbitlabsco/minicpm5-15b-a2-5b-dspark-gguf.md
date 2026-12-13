# OrbitLabsCo/MiniCPM5-15B-A2.5B-DSpark-GGUF

## Resumen

MiniCPM5-15B-A2.5B-DSpark-GGUF es la version cuantizada en GGUF del modelo borrador (draft model) que acompana a MiniCPM5-15B-A2.5B, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el equipo OpenBMB/MiniCPM. Este repositorio concreto, publicado por OrbitLabsCo, contiene unicamente los pesos del modelo draft en formato GGUF (BF16, 862 MB) disenado para decodificacion especulativa en llama.cpp junto al modelo principal. No es un modelo autonomo de proposito general, sino un componente auxiliar de aceleracion de inferencia.

El modelo se construye sobre la arquitectura DSpark de DeepSeek, descrita en el paper arXiv:2607.05147, y su funcion es proponer tokens candidatos que el modelo principal verifica en paralelo, reduciendo la latencia de generacion sin alterar la distribucion de salida. Esta pensado para despliegues en dispositivo (edge-ai, on-device) gracias a su reducido tamano y a la ventana de contexto larga que hereda del modelo base.

La relevancia actual radica en que permite acelerar la inferencia de un MoE de 15B parametros totales (2.5B activos) en hardware modesto, manteniendo la licencia Apache-2.0 y un formato compatible con el ecosistema llama.cpp. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado el 13 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpark (draft model para decodificacion especulativa), basada en la arquitectura del paper arXiv:2607.05147 |
| Parametros totales | 428.633.601 (segun safetensors del repo); el modelo principal asociado es de 15B totales / 2.5B activos |
| Parametros activos | no disponible para el draft; el modelo principal declara 2.5B activos |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | BF16 (unico fichero publicado: `MiniCPM5-15B-A2.5B-DSpark.gguf`, 862 MB) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (BF16) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente el modelo draft de la familia DSpark, una arquitectura de decodificacion especulativa propuesta por DeepSeek. El draft genera propuestas de tokens que el modelo principal MiniCPM5-15B-A2.5B valida, de modo que la salida final conserva la distribucion del modelo grande mientras se reduce el numero de pasos de decodificacion secuencial. El modelo principal es un MoE con 15B parametros totales y 2.5B activos, orientado a eficiencia en dispositivos.

Los datos de entrenamiento del modelo principal, segun los tags de la model card, incluyen los corpus de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. Esto sugiere un pipeline que combina preentrenamiento con datos web filtrados, datos de matematicas y codigo, ajuste supervisado (SFT) y aprendizaje por refuerzo (RL). No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset del draft.

## Capacidades

- Generacion de texto como componente auxiliar de decodificacion especulativa; no esta pensado para uso autonomo.
- Aceleracion de inferencia del modelo principal MiniCPM5-15B-A2.5B mediante propuestas de tokens verificadas en paralelo.
- Soporte de tool calling y function calling heredado del modelo principal (tag `tool-calling`).
- Capacidad de contexto largo (tag `long-context`), aunque la longitud exacta no se detalla.
- Orientacion a despliegue en dispositivo y edge (tags `on-device`, `edge-ai`).
- Soporte bilingue ingles y chino (en, zh).
- Integracion con llama.cpp mediante el tipo de especulacion `draft-dspark` y el parametro `--spec-draft-n-max 7`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar el par draft + modelo principal en llama.cpp para reducir la latencia de generacion en un servidor con GPU, usando `--spec-type draft-dspark` y `--spec-draft-n-max 7`.
- Despliegue en dispositivo (edge): gracias a los 862 MB del draft en BF16, puede combinarse con el modelo principal cuantizado en un portatil o mini-PC con GPU integrada.
- Asistentes conversacionales de baja latencia: la decodificacion especulativa mejora el tiempo hasta el primer token en flujos multi-turno con contexto moderado (el ejemplo usa 8192 tokens).
- Pipelines de agentes con tool calling: el modelo principal soporta function calling y el draft acelera las llamadas en bucle de un agente multi-paso.
- Generacion de codigo asistida: el modelo principal incluye datos UltraData-Code; el draft acelera la autocompletacion en editores o CI/CD.
- Experimentacion e investigacion: evaluar el impacto de la decodificacion especulativa DSpark sobre un MoE de 15B/2.5B en entornos academicos con hardware limitado.
- Servicios bilingues en y zh: atencion al cliente o generacion de contenido en ingles y chino con latencia reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "acceptance-length benchmarks" del modelo principal, pero no incluye cifras en el contenido proporcionado. No se inventan numeros.

## Requisitos de hardware

- VRAM del draft: aproximadamente 0.9 GB en BF16 (862 MB de fichero); negligible frente al modelo principal.
- VRAM total estimada: depende del modelo principal MiniCPM5-15B-A2.5B y de su cuantizacion (Q4_K_M en el ejemplo). No se dispone de cifras exactas para el modelo principal en esta informacion.
- GPU recomendadas: cualquier GPU con suficiente VRAM para el modelo principal; el draft anade una sobrecarga minima. El ejemplo usa `-ngl 99 --n-gpu-layers-draft 99`, es decir, offload completo a GPU.
- Cabe en GPU de consumo: el draft si; el modelo principal depende de su cuantizacion (no confirmado en la informacion disponible).
- Opciones de despliegue: llama.cpp (`llama-server`) con `--spec-type draft-dspark`. Otros motores (vLLM, TGI, Ollama) no se mencionan para este draft.
- Latencia y throughput: no disponibles; la mejora depende de la tasa de aceptacion del draft, que no se cuantifica en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-DSpark-GGUF (este) | 0.43B (draft) | no disponible | Apache-2.0 | GGUF | Draft para decodificacion especulativa en llama.cpp |
| MiniCPM5-15B-A2.5B-GGUF | 15B totales / 2.5B activos | no disponible | Apache-2.0 | GGUF | Modelo principal asociado |
| Otros drafts de decodificacion especulativa (p. ej. EAGLE, Medusa) | variable | variable | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El draft no es un modelo autonomo: su salida debe verificarse con el modelo principal; usarlo solo no produce generacion valida de proposito general.
- Riesgo de alucinacion inherente al modelo principal; el draft no corrige este comportamiento, solo acelera la decodificacion.
- Sesgos: la model card advierte de posibles salidas inexactas, sesgadas u ofensivas, y de manipulacion mediante jailbreaks.
- Idiomas: solo ingles y chino; el rendimiento en castellano no esta garantizado.
- Contexto: la longitud exacta no se documenta; el ejemplo de llama.cpp usa 8192 tokens, inferior a lo que sugiere el tag `long-context`.
- Licencia Apache-2.0: permite uso comercial, pero la model card exige uso legal y etico, y etiquetar contenido generado por IA donde sea requerido.
- Temas sensibles (politica, salud, finanzas, derecho): las respuestas no estan revisadas por expertos y no deben tratarse como asesoramiento profesional.
- El repositorio muestra 0 descargas y 0 likes, y fue creado recientemente; no hay evidencia de validacion comunitaria.
- El modelo se ofrece "AS IS", sin garantias.

## Enlaces

- Hugging Face: https://huggingface.co/OrbitLabsCo/MiniCPM5-15B-A2.5B-DSpark-GGUF
- Modelo principal: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Modelo principal GGUF: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Paper DSpark: https://arxiv.org/abs/2607.05147
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Wiki MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- README en chino: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF/blob/main/README-cn.md
- Licencia: https://github.com/OpenBMB/MiniCPM/blob/main/LICENSE
