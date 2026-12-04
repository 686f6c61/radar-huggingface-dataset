# zelusmeetai/MiniCPM5-1B-Q4_0-GGUF

## Resumen

MiniCPM5-1B-Q4_0-GGUF es una cuantizacion pura en Q4_0 del modelo MiniCPM5-1B, desarrollado originalmente por OpenBMB. Se trata de una redistribucion publicada por el usuario zelusmeetai cuyo objetivo es ofrecer pesos con todos los bloques en formato Q4_0, algo que las GGUFs oficiales no garantizan al mezclar K-quants y Q4_1. Esta uniformidad es un requisito tecnico del backend Qualcomm Hexagon (NPU) de llama.cpp y de las pruebas de autodiagnostico en GPU.

El modelo base es un transformer denso de aproximadamente 1.080 millones de parametros, pensado para inferencia en dispositivo (on-device) y entornos con recursos limitados. El repositorio ocupa unos 0,6 GB y el archivo GGUF resultante pesa 613.250.432 bytes, lo que lo hace viable en moviles, mini-PCs y GPUs de consumo.

La relevancia de esta ficha radica en que documenta una variante de cuantizacion especifica para aceleradores NPU y para pipelines que exigen bloques Q4_0 homogeneos. No aporta mejoras de calidad respecto al original, sino compatibilidad de formato. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura MiniCPM5 de OpenBMB; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 1.080.632.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (bloques homogeneos); el modelo base ofrece Q8_0 y otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `MiniCPM5-1B-Q4_0.gguf`, 613.250.432 B) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base MiniCPM5-1B mas alla de su naturaleza transformer y su tamano de 1.080 millones de parametros. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

El proceso de creacion de esta variante si esta documentado: se parte de `MiniCPM5-1B-Q8_0.gguf` del repositorio oficial openbmb/MiniCPM5-1B-GGUF (commit `5385560dd3e232bcc3577fd9442c332cad2facbd`, SHA-256 `0dc7638539067268774c275a14a6ec9c7e01f7eeb2cff606c8590361fa527e4c`) y se recuantiza con `llama-quantize` de llama.cpp release b12774 mediante el comando `llama-quantize --allow-requantize --pure MiniCPM5-1B-Q8_0.gguf MiniCPM5-1B-Q4_0.gguf Q4_0`. La innovacion tecnica es la flag `--pure`, que fuerza todos los pesos de bloque a Q4_0, habilitando el backend Hexagon NPU y las pruebas de GPU.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del repositorio indica uso previsto para dialogo.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con APIs de inferencia estandar.
- Inferencia on-device: disenado para ejecutarse en dispositivos con recursos limitados (tag `on-device`).
- Compatibilidad con llama.cpp: formato GGUF nativo, ejecutable con el runtime de llama.cpp.
- Compatibilidad con backend Hexagon NPU: los bloques Q4_0 puros permiten el uso del acelerador NPU de Qualcomm.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en moviles con NPU Qualcomm: el formato Q4_0 puro es requisito del backend Hexagon de llama.cpp, por lo que este GGUF permite desplegar el modelo en dispositivos Android con aceleracion NPU, algo imposible con las GGUFs oficiales que mezclan K-quants.
- Asistentes conversacionales locales: con 1.080 millones de parametros y ~613 MB en disco, el modelo cabe en telefonos y mini-PCs para chatbots offline sin conexion.
- Prototipado rapido en llama.cpp: al ser un GGUF estandar, se carga directamente con `llama-cli` o `llama-server` para pruebas de concepto sin infraestructura GPU.
- Pruebas de autodiagnostico en GPU: la model card menciona que las pruebas de self-test en GPU requieren bloques Q4_0, por lo que este archivo sirve como referencia de validacion de hardware.
- Despliegue en entornos con restricciones de memoria: 613 MB de pesos permiten ejecucion en dispositivos con 1-2 GB de RAM disponible.
- Integracion en pipelines de CI para validacion de cuantizaciones: util para comparar comportamiento entre Q8_0 y Q4_0 puro en pruebas automatizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,0 GB con Q4_0 (pesos de 613 MB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es demasiado pequeno para requerir A100 o H100, que quedarian infrautilizadas.
- GPU de consumo: cabe holgadamente en GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en iGPUs modernas.
- Despliegue: llama.cpp (runtime de referencia), Ollama (previa conversion o importacion), y cualquier frontend compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en el momento de redaccion.
- Aceleracion NPU: backend Hexagon de llama.cpp en dispositivos Qualcomm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B-Q4_0-GGUF (esta ficha) | 1.080 M | no disponible | GGUF Q4_0 puro | Apache-2.0 | Requiere bloques Q4_0 homogeneos para Hexagon NPU |
| openbmb/MiniCPM5-1B-GGUF (base) | 1.080 M | no disponible | GGUF mixto (Q8_0, K-quants, Q4_1) | Apache-2.0 | Repositorio oficial; no garantiza Q4_0 puro |
| Modelos ~1B de la familia Qwen o Llama | ~1.000-1.500 M | variable | safetensors, GGUF | variable | Alternativas de tamano similar; datos concretos no disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- Es una recuantizacion, no un modelo nuevo: la calidad puede degradarse respecto a Q8_0 por la perdida de precision de Q4_0.
- El autor del repositorio (zelusmeetai) no es el desarrollador original; el soporte y las garantias dependen de OpenBMB.
- La model card original declara Apache-2.0 pero no incluye archivo LICENSE; este repositorio anade el texto canonico de Apache-2.0, lo que conviene verificar antes de uso comercial.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- Idiomas soportados no documentados; el rendimiento fuera del ingles o chino es incierto.
- Longitud de contexto no disponible; no se debe asumir una ventana larga sin verificacion empirica.
- Con 1.080 millones de parametros, las capacidades de razonamiento complejo, codigo y matematicas son limitadas en comparacion con modelos de mayor tamano.
- El backend Hexagon NPU de llama.cpp es experimental y puede presentar inestabilidad segun la version.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/MiniCPM5-1B-Q4_0-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B-GGUF
- llama.cpp (runtime y herramienta `llama-quantize`): https://github.com/ggml-org/llama.cpp
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
