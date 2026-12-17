# thetrung/bonsai-2.5-27b-basalt-mtp

## Resumen
Bonsai 2.5 27B basalt MTP es la conversion al formato de paquete `basalt` (`.basalt`) del modelo oficial Ternary Bonsai 2.5 27B en cuantizacion ternaria de 2 bits, derivado de Qwen/Qwen3.8-27B. Lo publica el usuario thetrung en Hugging Face y se distribuye sin entrenamiento adicional: es el gemelo de control del GGUF oficial de Bonsai 2.5, pensado para ejecutar el modelo en el runtime basalt con decodificacion especulativa mediante Multi-Token Prediction (MTP).

El paquete ocupa aproximadamente 8 GB e incluye los pesos de borrador (draft) de MTP para decodificacion especulativa, lo que permite acelerar la generacion en el runtime. La relevancia actual radica en que combina una cuantizacion ternaria extrema (2 bits) con decodificacion especulativa y soporte para cargas agenticas y tool calling, reduciendo el requisito de VRAM a unos 7,2 GiB para un modelo de 27B.

Al tratarse de una conversion sin entrenamiento privado, su interes es principalmente como linea base reproducible para experimentos y comparativas en el runtime basalt, no como un modelo afinado para tareas concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion hibrida (base Qwen/Qwen3.8-27B); decodificacion especulativa MTP |
| Parametros totales | 27B (segun el nombre del modelo; no se detalla desglose en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (configurable en tiempo de ejecucion mediante `--max-context`) |
| Tipos de cuantizacion | Ternaria 2-bit (Q2_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | basalt pack (`.basalt`), ~8 GB |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.8-27B y aplica una cuantizacion ternaria de 2 bits (Q2_0). La model card indica que la arquitectura base emplea atencion hibrida, aunque no detalla la composicion exacta de capas ni el mecanismo concreto de esa atencion hibrida. El paquete incluye pesos de borrador MTP para decodificacion especulativa, una tecnica que predice varios tokens por paso y los verifica con el modelo principal para aumentar el throughput.

No se ha aplicado entrenamiento adicional: el paquete se convierte desde el GGUF oficial `Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf` mediante el conversor de basalt. Por tanto, no hay datos sobre numero de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO en la informacion disponible. El autor lo describe explicitamente como control sin entrenar, destinado a servir de linea base para experimentos en el runtime basalt.

## Capacidades
- Generacion de texto en el pipeline `text-generation`.
- Soporte declarado para cargas agenticas y tool calling (etiquetas `agentic` y `tool-calling`).
- Decodificacion especulativa mediante pesos MTP incluidos en el paquete.
- Compatibilidad con API compatible con OpenAI a traves de `basalt serve`.
- Capacidades multilingues: no disponible.
- Razonamiento, codigo, matematicas o vision: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso
- Linea base de evaluacion en el runtime basalt: sirve como control sin entrenar para medir el efecto de experimentos de ajuste o de cambios en el runtime, comparando contra el GGUF oficial.
- Servicio local de generacion de texto con API compatible con OpenAI: se despliega con `basalt serve` en el puerto 8080 y cualquier cliente OpenAI apunta a `http://127.0.0.1:8080/v1`, util para prototipos en maquina local.
- Pruebas de decodificacion especulativa: los pesos MTP permiten medir ganancias de throughput frente a decodificacion estandar en el mismo hardware.
- Evaluacion de cuantizacion ternaria 2-bit: permite estudiar la degradacion de calidad frente al modelo base Qwen/Qwen3.8-27B con un requisito de VRAM de ~7,2 GiB.
- Flujos agenticos y tool calling en entornos de investigacion: las etiquetas del modelo indican soporte para llamadas a herramientas, adecuado para probar pipelines de agentes en local.
- Integracion en pipelines de CI para pruebas de regresion del runtime basalt: al ser un paquete reproducible con hash SHA-256 publicado, se puede verificar integridad en cada ejecucion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 7,2 GiB segun la model card, con el paquete de ~8 GB en disco.
- GPU recomendadas: no disponible de forma explicita; por el requisito de VRAM, encaja en GPU de consumo con 8 GB o mas, como RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB o RTX 4090.
- Cabe en GPU de consumo: si, con al menos ~8 GB de VRAM disponibles.
- Opciones de despliegue: runtime basalt (fork de thetrung), compilado con `make` y servido con `basalt serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible; la decodificacion especulativa MTP deberia mejorar el throughput frente a decodificacion estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai 2.5 27B basalt MTP (este) | 27B | no disponible | Ternaria 2-bit | Apache-2.0 | Hugging Face, formato `.basalt` |
| Ternary Bonsai 2.5 27B Q2_0 MTP (GGUF oficial) | 27B | no disponible | Ternaria 2-bit | Apache-2.0 | GGUF oficial; mismo origen |
| Qwen/Qwen3.8-27B (modelo base) | 27B | no disponible | No disponible | no disponible | Hugging Face |

La comparativa se limita a estos tres por falta de datos sobre alternativas equivalentes en cuantizacion ternaria 2-bit con MTP en la informacion proporcionada.

## Limitaciones y advertencias
- Es un modelo sin entrenamiento adicional: no debe esperarse comportamiento afinado ni mejoras sobre el GGUF oficial.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad tras la cuantizacion ternaria 2-bit.
- La cuantizacion a 2 bits puede degradar la precision en tareas de razonamiento, codigo y matematicas; no hay datos para cuantificar el impacto.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue concreto.
- Requiere el fork del runtime basalt de thetrung; no es compatible directamente con vLLM, llama.cpp u Ollama segun la informacion disponible.
- La longitud de contexto y el tipo de KV cache dependen de las opciones del runtime (`--kv`, `--max-context`), no del paquete.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.8-27B, no disponible en la informacion proporcionada.
- Riesgo de alucinacion no evaluado; al ser un control sin entrenar, se recomienda validar salidas antes de uso en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/thetrung/bonsai-2.5-27b-basalt-mtp
- Repositorio del runtime basalt: https://github.com/thetrung/basalt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
