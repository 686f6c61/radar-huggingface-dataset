# oritek/Qwen3-1.7B-Cunxin_3_0-W4A16-CTX1024

## Resumen

Qwen3-1.7B-Cunxin_3_0-W4A16-CTX1024 es un artefacto de inferencia offline derivado de Qwen/Qwen3-1.7B, el modelo denso de 1.700 millones de parametros de la familia Qwen3 de Alibaba. Lo publica el usuario oritek y no es un modelo entrenado desde cero, sino una conversion del checkpoint original mediante la herramienta Cunxin 3.0, que lo empaqueta en el formato OfflineModel propio de esa cadena de herramientas y aplica cuantizacion de pesos en 4 bits con activaciones en 16 bits (W4A16).

El resultado esta pensado para ejecutarse en chips NPU compatibles con Cunxin 3.0, no en GPUs convencionales, y con una ventana de contexto recortada a 1024 tokens, muy por debajo de los 32.768 tokens nativos de Qwen3-1.7B. El repositorio ocupa 3,1 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es acotada: interesa a quienes despliegan modelos en hardware embebido o NPU con el toolchain de Cunxin y necesitan un artefacto listo para usar con `openai_server`, que expone una API compatible con el protocolo de chat completions de OpenAI. No es util para fine-tuning, para contextos largos ni para pipelines estandar de PyTorch, vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B); empaquetada como OfflineModel de Cunxin 3.0 |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (segun el nombre del artefacto y la model card) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | OfflineModel de Cunxin 3.0 (no safetensors ni GGUF estandar); el modelo base original usa safetensors |
| Frameworks declarados | PyTorch |
| Tamano del repositorio | 3,1 GB |
| Plataformas soportadas | chips compatibles con Cunxin 3.0 (ver npu_toolchain_doc) |
| Tarea | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer denso de tipo decoder-only con 1.700 millones de parametros, entrenado por Alibaba. La model card de este repositorio no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF, DPO) del modelo original; esa informacion corresponde a la model card oficial de Qwen3-1.7B y no se reproduce aqui.

La innovacion tecnica de este artefacto no esta en el entrenamiento sino en el pipeline de conversion: la herramienta `omg` toma el indice de safetensors, la configuracion y el tokenizador del modelo original y genera un OfflineModel especifico para la cadena Cunxin 3.0, aplicando cuantizacion W4A16 y fijando el contexto en 1024 tokens. El artefacto se ejecuta en el dispositivo mediante `openai_server`, que puede funcionar en modo prompt (una sola pregunta y respuesta) o en modo servidor HTTP, levantando un endpoint compatible con OpenAI chat completions al que se conecta un cliente desde un PC. La model card advierte de que, si el driver no es la ultima version, debe descargarse la rama de release correspondiente en lugar del artefacto de la rama por defecto.

## Capacidades

- Generacion de texto conversacional en chino e ingles, heredada de Qwen3-1.7B.
- Razonamiento basico y respuesta a preguntas de un solo turno en modo prompt.
- Servicio de chat multi-turno mediante `openai_server` en modo servidor, con un cliente compatible con el protocolo OpenAI.
- Integracion con agentes de escritorio que hablan chat completions (la model card recomienda ChatBox).
- Capacidades de codigo y matematicas del modelo base: no documentadas en esta model card, por lo que no se pueden confirmar para este artefacto.
- Tool calling y function calling: no documentado en esta model card.
- Vision, audio o modo thinking explicito: no documentado para este artefacto.

## Casos de uso

- Asistente conversacional embebido en dispositivo: el artefacto se ejecuta en la NPU con `openai_server` en modo servidor y atiende peticiones de chat desde un PC de la misma red, sin depender de la nube.
- Demostraciones de QA de un solo turno: el modo prompt permite lanzar una pregunta y obtener la respuesta en el propio dispositivo, util para validar el despliegue tras la conversion.
- Pruebas de integracion con clientes OpenAI: cualquier herramienta que apunte a `http://host:8000` puede conectarse al servidor del dispositivo, lo que sirve para verificar compatibilidad de protocolo antes de portar una aplicacion.
- Prototipos de asistente local en chino o ingles: con contexto de 1024 tokens encaja en dialogos cortos, resumenes breves o clasificacion de textos pequenos en el propio hardware.
- Validacion de la cadena de conversion Cunxin 3.0: sirve como referencia para comprobar que un modelo Qwen3 convertido con `omg` produce salidas coherentes antes de convertir otros checkpoints.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en el dispositivo, los datos de entrada no salen del hardware local, lo que resulta adecuado para pruebas de concepto en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de latencia o throughput en las plataformas soportadas.

## Requisitos de hardware

- No se ejecuta en GPU convencionales: el formato OfflineModel de Cunxin 3.0 esta destinado a chips NPU compatibles con esa cadena de herramientas.
- VRAM estimada: no aplica en el sentido habitual; el consumo depende de la NPU objetivo y del driver. El repositorio ocupa 3,1 GB en disco.
- GPU recomendadas: no disponible; la model card no menciona A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el artefacto no esta pensado para ese hardware.
- Opciones de despliegue: `openai_server` en modo prompt o en modo servidor HTTP (puerto configurable, por ejemplo 8000), sobre las plataformas de Cunxin 3.0.
- vLLM, llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Cunxin_3_0-W4A16-CTX1024 | 1,7 B | 1024 | OfflineModel Cunxin 3.0 | Apache 2.0 | Hugging Face y ModelScope |
| Qwen/Qwen3-1.7B (modelo base) | 1,7 B | 32.768 nativo | safetensors | Apache 2.0 | Hugging Face |
| Qwen3-1.7B en GGUF (cuantizaciones de la comunidad) | 1,7 B | 32.768 nativo | GGUF | Apache 2.0 | Hugging Face |

La comparacion se limita a parametros y formato porque no hay datos de rendimiento publicados para este artefacto. Frente al modelo base, la diferencia practica es el contexto reducido a 1024 tokens, la cuantizacion W4A16 y el formato propietario de Cunxin 3.0, que restringe el hardware de destino.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens: insuficiente para conversaciones largas, documentos extensos o razonamiento multi-paso con historial amplio.
- Formato propietario: no es compatible con safetensors, GGUF, vLLM, llama.cpp, Ollama ni TGI; requiere el toolchain Cunxin 3.0 y hardware NPU compatible.
- Dependencia de version de driver: si el driver no es el ultimo, hay que descargar la rama de release correspondiente, lo que anade complejidad operativa.
- Idiomas declarados solo chino e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion inherente a un modelo de 1,7 B, agravado por la cuantizacion a 4 bits de los pesos.
- No hay informacion sobre sesgos del modelo base ni sobre evaluaciones de seguridad en esta model card.
- Sin descargas ni likes en el momento de la consulta y sin pipeline declarado: la trazabilidad y el soporte de la comunidad son minimos.
- Licencia Apache 2.0 permite uso comercial, pero la model card no detalla condiciones adicionales del toolchain Cunxin 3.0 ni de las plataformas de destino.
- No se han publicado benchmarks que permitan estimar la perdida de calidad introducida por la cuantizacion W4A16.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oritek/Qwen3-1.7B-Cunxin_3_0-W4A16-CTX1024
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Descarga via ModelScope: `modelscope download 'oritek/Qwen3-1.7B-Cunxin_3_0-W4A16-CTX1024'`
- Documentacion del toolchain: npu_toolchain_doc (referenciada en la model card, sin URL publica en la informacion disponible)
