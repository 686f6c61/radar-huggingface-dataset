# nguyenvandang/lab21-logix-qwen3-0.6b

## Resumen

LAB 21 LogiX tool-call adapter es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario nguyenvandang en el contexto del laboratorio LAB 21 (VinUni-AI20k, Track3, Day21). Su propósito es dotar a un modelo pequeño de 0,6 mil millones de parámetros de la capacidad de emitir llamadas a herramientas (tool calling) siguiendo un contrato concreto, entrenado sobre trayectorias sintéticas de LogiX-VN en un entorno SQLite de logística. No es un modelo completo, sino un adaptador PEFT que requiere cargar el modelo base Qwen3-0.6B.

El modelo resuelve un problema acotado: demostrar que un transformer pequeño puede aprender un contrato de tool calling específico mediante SFT con LoRA, con un coste de entrenamiento mínimo (Google Colab T4). El repositorio incluye tanto el adaptador PEFT en safetensors como versiones fusionadas en GGUF (Q8_0 y Q4_K_M) para su uso con llama.cpp.

Es relevante como ejemplo reproducible de ajuste fino eficiente y de despliegue de adaptadores en formatos cuantizados, más que como modelo de propósito general. La cobertura del benchmark sintético es limitada y el propio autor advierte que no representa producción logística real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con adaptador LoRA (PEFT) |
| Parametros totales | 596.049.920 (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M incluidos en el repositorio; adaptador en safetensors |
| Idiomas soportados | vietnamita (vi) segun la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (fusionado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El ajuste se realizó mediante LoRA (Low-Rank Adaptation) con la librería PEFT, entrenando únicamente los pesos de bajo rango sobre las trayectorias sintéticas de tool calling LogiX-VN. El entrenamiento se ejecutó en una GPU Google Colab T4, lo que sitúa el coste computacional en el rango de una única GPU consumer.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. El autor indica que el entrenamiento siguió un contrato de tool calling y que el benchmark sintético describe un entorno SQLite propio del laboratorio. El repositorio incluye además pesos fusionados en GGUF (Q8_0 y Q4_K_M) para su uso con llama.cpp, lo que permite desplegar el modelo sin cargar el adaptador por separado.

## Capacidades

- Generación de llamadas a herramientas (tool calling) siguiendo un contrato específico definido en el laboratorio.
- Conversación multi-turno (tag `conversational` en el repositorio).
- Generación de texto general, heredada del modelo base Qwen3-0.6B.
- Soporte de modo thinking del modelo base, desactivable mediante `enable_thinking=false` en la plantilla de chat GGUF.
- Capacidades multilingües limitadas: la model card declara vietnamita como idioma.
- No se documentan capacidades de visión, audio ni agentes autónomos multi-paso más allá del tool calling entrenado.

## Casos de uso

- Prototipado de asistentes de logística: el adaptador puede emitir llamadas estructuradas a una base de datos SQLite de inventario o envíos, siguiendo el contrato LogiX-VN sobre el que fue entrenado, lo que permite validar pipelines de tool calling con un modelo de 0,6 B.
- Evaluación de técnicas de SFT con LoRA: sirve como referencia reproducible para comparar el efecto de un adaptador de bajo rango frente al modelo base en tareas de function calling, con un coste de entrenamiento de una T4.
- Despliegue en entornos con recursos limitados: las versiones GGUF Q4_K_M permiten ejecutar el modelo en CPU o en GPUs consumer de gama baja mediante llama.cpp, útil para demos y pruebas de integración.
- Integración en pipelines de CI/CD para pruebas de contrato: el adaptador puede usarse como fixture que verifica que un esquema de herramientas se respeta en cada build, dado su reducido tamaño y su formato GGUF listo para llama-server.
- Enseñanza y laboratorios: adecuado como material docente para ilustrar el ciclo completo de ajuste fino (dataset sintético, LoRA, fusión de pesos, cuantización y evaluación) en un curso de IA aplicada.
- Generación de consultas SQL asistidas en un dominio acotado: el modelo puede traducir instrucciones en vietnamita a llamadas contra el esquema SQLite del laboratorio, siempre que el esquema coincida con el del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un benchmark sintético propio del laboratorio, pero no incluye cifras numéricas ni comparaciones en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,6 B en FP16 ocupa aproximadamente 1,2 GB; el adaptador LoRA añade una cantidad no especificada. La versión GGUF Q4_K_M reduce el peso a unos 0,4 GB y Q8_0 a unos 0,7 GB, cifras estimadas a partir del tamaño de parámetros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; el entrenamiento se realizó en una T4 (16 GB), suficiente para el ajuste LoRA.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp con `llama-server --jinja`, Ollama (convirtiendo el GGUF), PEFT con Transformers para el adaptador, y vLLM o TGI para el modelo base fusionado (no verificado en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LAB 21 LogiX (este) | 0,6 B (base) + LoRA | no disponible | Entrenado en contrato específico | apache-2.0 | Hugging Face, GGUF incluido |
| Qwen3-0.6B (base) | 0,6 B | no disponible | Capacidad nativa limitada | apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32 768 tokens (según documentación pública del modelo base) | Soporte nativo de function calling | apache-2.0 | Hugging Face |

La comparación con Qwen2.5-0.5B-Instruct se basa en datos públicos del modelo base y no en evaluaciones directas frente a este adaptador; no se dispone de cifras de rendimiento comparadas en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el benchmark sintético tiene cobertura limitada de logística de producción; el modelo no debe usarse como sistema real de gestión logística sin validación adicional.
- Riesgo de alucinación en llamadas a herramientas fuera del contrato entrenado: el adaptador solo ha visto el esquema LogiX-VN y puede generar argumentos inválidos ante herramientas distintas.
- Idiomas: la model card declara únicamente vietnamita; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Sesgos: no disponibles; no se documenta la composición del dataset sintético ni posibles sesgos inducidos.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3-0.6B tiene su propia licencia que debe verificarse por separado.
- Es un adaptador, no un modelo autónomo: requiere cargar Qwen3-0.6B y aplicar el adaptador, o bien usar los GGUF fusionados incluidos.
- El modo thinking del modelo base debe desactivarse (`enable_thinking=false`) para reproducir el benchmark del laboratorio, según la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nguyenvandang/lab21-logix-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del laboratorio (procedimiento de evaluación y datos fuente): https://github.com/VinUni-AI20k/K5-L34-Track3-Day21-LoRA-SFT-Lab-Student
