# shoumenchougou/RWKV7-G1n-2.9B-GGUF

## Resumen

RWKV7-G1n-2.9B-GGUF es una cuantización en formato GGUF del modelo base RWKV-7 G1n de 2.900 millones de parámetros, publicada por el usuario shoumenchougou a partir del checkpoint original de BlinkDL. RWKV-7, conocido como "Goose", es un modelo de lenguaje causal recurrente sin atención (attention-free): sustituye la caché KV que crece con la secuencia por un estado recurrente de tamano constante, lo que implica un coste de inferencia por token constante independientemente de la longitud del contexto.

El modelo está pensado para inferencia local con Ollama (version 0.33.2 o posterior) y llama.cpp, con contexto configurado de hasta 65.536 tokens. Se distribuye en cinco cuantizaciones (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y FP16) bajo licencia Apache 2.0, con soporte declarado para doce idiomas: inglés, chino, francés, español, alemán, portugués, ruso, italiano, japonés, coreano, vietnamita y árabe.

Su relevancia actual reside en que ofrece una alternativa a los transformers con atención para despliegues locales con memoria acotada: al no almacenar una caché KV proporcional al contexto, el consumo de memoria durante la generación depende principalmente de los pesos y del estado recurrente, no de la longitud de la secuencia. Es importante senalar que se trata de un modelo base, no de un asistente alineado para instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 ("Goose"), transformer recurrente sin atención (attention-free) |
| Parametros totales | 2.948.229.120 (2,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (configurado en el Modelfile de Ollama) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 y FP16 |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

Detalle de los archivos GGUF publicados:

| Archivo | Tamano | Bytes | Uso recomendado |
|---|---:|---:|---|
| `rwkv7-g1n-2.9b-Q4_K_M.gguf` | 1,75 GiB | 1.875.798.304 | Punto de partida y valor por defecto formal de Ollama |
| `rwkv7-g1n-2.9b-Q5_K_M.gguf` | 2,06 GiB | 2.211.342.624 | Opción intermedia entre Q4 y Q6 |
| `rwkv7-g1n-2.9b-Q6_K.gguf` | 2,39 GiB | 2.567.858.464 | Mayor precisión de pesos |
| `rwkv7-g1n-2.9b-Q8_0.gguf` | 3,03 GiB | 3.258.607.936 | Mayor cuantización del repositorio |
| `rwkv7-g1n-2.9b-20261212-ctx65536-FP16.gguf` | 5,53 GiB | 5.932.476.736 | Pesos mayoritariamente F16 |

## Arquitectura y entrenamiento

RWKV-7 es un modelo de lenguaje causal recurrente que prescinde del mecanismo de atención. En lugar de mantener una caché KV cuyo tamano crece linealmente con la secuencia procesada, conserva un estado recurrente de tamano fijo, lo que da lugar a un coste computacional constante por token generado y a un estado de secuencia acotado. A diferencia de las RNN clásicas, el entrenamiento sigue siendo paralelizable, lo que permite entrenar estos modelos con técnicas habituales de los transformers.

El checkpoint G1n deriva del modelo base `BlinkDL/rwkv7-g1`, cuyo archivo original `rwkv7-g1n-2.9b-20261212-ctx65536.pth` ocupa 5.896.273.469 bytes (SHA-256 `2dc721a74989fd7944a3844436d9ba060b372e42c885b9778663365535904b32`). Las cuantizaciones Q4_K_M, Q5_K_M y Q6_K se generaron con calibración activation-aware de RWKV-7 sobre 33 secuencias y 24.576 posiciones, con embeddings en Q6_K y cabeza de salida a la misma precisión que el cuerpo. La model card no detalla el numero de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La referencia técnica es el paper arXiv:2503.14456v2.

## Capacidades

- Generación de texto autoregresiva en modo causal con contexto de hasta 65.536 tokens.
- Modelo base multilingüe con soporte declarado para 12 idiomas (en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar).
- Interfaz conversacional mediante la plantilla "Go Bot" incluida en el `Modelfile.ollama`, con etiquetas de turno `User:` y token de parada `✿`.
- Compatibilidad con llama.cpp y Ollama 0.33.2 o posterior, lo que permite ejecución local en CPU y GPU.
- Estado recurrente de tamano constante: la memoria de estado no crece con la longitud de la secuencia.
- Soporte de dos modos de pensamiento (thinking) según la model card, aunque el autor indica que deben verificarse en los artefactos G1n reales antes de publicar.
- No dispone de tool calling, function calling ni capacidades de visión o audio documentadas.
- No es un modelo instruido ni alineado para seguridad: puede no seguir instrucciones de forma consistente.

## Casos de uso

- Generación de texto local en equipos sin GPU dedicada: con Q4_K_M (1,75 GiB) el modelo cabe en RAM de un portátil convencional y se ejecuta con Ollama o llama.cpp, lo que permite prototipar sin coste de API.
- Procesamiento de documentos largos: el contexto de 65.536 tokens y el estado recurrente de tamano fijo permiten resumir o continuar textos extensos sin que la memoria de estado crezca con la longitud, algo ventajoso frente a transformers con caché KV en hardware limitado.
- Generación de texto multilingüe: con 12 idiomas declarados, es adecuado para tareas de continuación de texto o generación de borradores en español, francés, alemán, chino o árabe en entornos locales.
- Base para fine-tuning específico de dominio: al ser un modelo base con licencia Apache 2.0, se puede ajustar con datos propios (por ejemplo, documentación técnica o corpus jurídico) sin restricciones comerciales de licencia.
- Experimentación en investigación sobre arquitecturas recurrentes: sirve para comparar el rendimiento de RWKV-7 frente a transformers de tamano similar en tareas de modelado de lenguaje y evaluar el coste constante por token.
- Integración en pipelines de generación por lotes: la ausencia de caché KV creciente simplifica la gestión de memoria en servidores que procesan muchas peticiones con longitudes variables.
- Chat conversacional básico: mediante la plantilla Go Bot incluida se puede desplegar una interfaz de chat local, aunque con la advertencia de que el modelo no está alineado para seguir instrucciones complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,75 GiB de pesos en Q4_K_M, 2,06 GiB en Q5_K_M, 2,39 GiB en Q6_K, 3,03 GiB en Q8_0 y 5,53 GiB en FP16, mas el estado recurrente y el overhead del runtime. El autor advierte de que el tamano del archivo no garantiza el uso total de RAM o VRAM.
- GPU recomendadas: no hay recomendaciones específicas en la información disponible; por tamano, cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar las cuantizaciones Q4 a Q8, y una RTX 3060, RTX 4060 o RTX 4090 son opciones razonables para Q4_K_M y Q6_K. En GPUs de datacenter (A100, H100) el modelo queda sobradamente holgado.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM para Q4_K_M; las versiones Q6_K y Q8_0 requieren algo más de margen.
- Opciones de despliegue: Ollama 0.33.2 o posterior (con `Modelfile.ollama` incluido) y llama.cpp. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La arquitectura garantiza coste constante por token generado, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-G1n-2.9B-GGUF | 2,9B | 65.536 | Recurrente sin atención (RWKV-7) | Apache 2.0 | GGUF en Hugging Face, Ollama, llama.cpp |
| BlinkDL/rwkv7-g1 (original) | 2,9B | 65.536 | Recurrente sin atención (RWKV-7) | Apache 2.0 | Checkpoint .pth en Hugging Face |
| Alternativas transformer de ~3B | no disponible | no disponible | Transformer con atención | variable | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables concretos en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Es un modelo base, no un asistente instruido: la model card advierte explícitamente de que puede no seguir instrucciones de forma consistente, aunque la plantilla Go Bot ofrezca una interfaz conversacional.
- Riesgo de alucinación: al no estar alineado ni ajustado con RLHF/DPO documentado, la generación puede contener afirmaciones incorrectas o incoherentes.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al tratarse de un modelo base entrenado con datos web multilingües, es previsible que herede sesgos de esos corpus.
- Idiomas: aunque se declaran 12 idiomas, no se publican evaluaciones por idioma; el rendimiento en idiomas distintos del inglés y el chino puede ser inferior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no hay restricciones adicionales documentadas.
- Caveats para producción: el autor indica que la importación y la generación deben verificarse en los artefactos G1n reales en ambos modos de pensamiento antes de publicar; además, el soporte de RWKV-7 en Ollama requiere la version 0.33.2 o posterior.
- El repositorio tiene 814 descargas y 0 likes en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria.
- La integridad de los archivos debe verificarse con los SHA-256 publicados antes de su uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shoumenchougou/RWKV7-G1n-2.9B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint original G1n: https://huggingface.co/BlinkDL/rwkv7-g1/blob/e2703625592aac50693ba6fa95d07f03f6ae067d/rwkv7-g1n-2.9b-20261212-ctx65536.pth
- Paper RWKV-7: https://arxiv.org/abs/2503.14456v2
- Repositorio GitHub RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Web oficial RWKV: https://www.rwkv.com/
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
