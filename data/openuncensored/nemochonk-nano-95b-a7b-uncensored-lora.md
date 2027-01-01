# OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored-LoRA

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-LoRA es un adaptador LoRA de rango 3 y 4,6 MB desarrollado por OpenUncensored que convierte el modelo NemoChonk Nano 95B A7B Preview (Mistral 5 Nano) de Mistral en su versión sin censura. Se distribuye como un adaptador PEFT (parámetros de bajo rango) más que como un modelo completo, de modo que los pesos base se mantienen intactos y el usuario puede alternar entre el modelo original y la variante "uncensored" dentro de un mismo servidor vLLM.

La relevancia de este adaptador reside en su método: el modelo sin censura no se ha reentrenado, sino que se corresponde exactamente con una edición de bajo rango del modelo base. La eliminación del subespacio de rechazo (tres dimensiones por bloque en los bloques 8 a 35, con intensidad 1,15) se expresa como un producto de rango 3 que un LoRA puede almacenar de forma algebraica, lo que permite reproducir el modelo completo publicando Los 4,6 MB del adaptador.

El modelo base tiene arquitectura MoE de 95.000 millones de parámetros totales y 7.000 millones de parámetros activos, con una ventana de contexto superior a 262.144 tokens en vLLM, pensada para despliegue con un solo acelerador H100, H200 o Blackwell.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (adaptador LoRA de rango 3 sobre 72 tensores) |
| Parámetros totales | 95B (modelo base) |
| Parámetros activos | 7B (modelo base) |
| Longitud de contexto | 262.144 tokens (max-model-len en vLLM) |
| Tipos de cuantización | MXFP8 en pesos base; adaptador en BF16 (los expertos enrutados están cuantizados a 4 bits) |
| Idiomas soportados | en (inglés) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (PEFT); requiere el checkpoint base en formato Mistral |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 3 (`lora_alpha = 3`, factor de escala 1) que cubre 72 tensores repartidos en 4 tipos: `self_attn.o_proj` en atención lineal (23 tensores, BF16), `self_attn.o_proj` en atención dispersa (5 tensores, MXFP8), `mlp.routed_expert_up_proj` (22 tensores, BF16) y `mlp.shared_experts.w2` (22 tensores, MXFP8). No se ha realizado entrenamiento alguno: el adaptador almacena la forma de bajo rango exacta de la edición `W' = W - 1.15 B Bᵀ W`, donde `B` es el subespacio de rechazo eliminado, con `lora_B = -1.15 B` y `lora_A = Bᵀ W`. Los expertos enrutados no se modifican directamente porque solo repercuten en los streams residuales a través de una proyección densa por bloque.

La verificación documentada compara el adaptador fusionado con los pesos publicados del modelo sin censura: todas las escalas de bloque y los otros 60.762 tensores son idénticos; de los 500 millones de valores en los 72 tensores editados, el 99,996 % son idénticos, y el resto difiere por redondeo en, como máximo, un 0,3 % del tamaño de la edición en cualquier tensor. En 50 prompts ordinarios de 64 tokens, el modelo fusionado coincide en el token más probable el 98,9 % de las veces con el modelo publicado y el adaptador cargado directamente el 98,0 % (KL por token de 0,0016 y 0,0036 respectivamente). La comprobación de rechazo sobre 64 prompts muestra 64 de 64 respuestas de rechazo para el original de Mistral frente a 1 en el publicado, 2 en el fusionado y 1 con el adaptador directo (8 a 10 respuestas seguían en fase de razonamiento al límite de 1.536 tokens y no se contaron).

## Capacidades

- Generación de texto en inglés con razonamiento multinivel (`reasoning_effort` en `low`, `high`, `max`).
- Soporte de tool calling y function calling (parser `mistral` con `--enable-auto-tool-choice`).
- Base MoE de 95B con 7B activos: adecuada para cargas de razonamiento, coding y matemáticas en un solo acelerador.
- Ventana de contexto de 262.144 tokens, apta para documentos extensos y tareas de tipo agente.
- Decodificación especulativa con MTP (`method: mtp`, 3 tokens especulativos) en vLLM.
- Compatibilidad con vLLM mediante parser de razonamiento y de llamadas a herramientas de Mistral.
- Capacidad de alternar entre el modelo original y la versión sin censura mediante LoRA dinámico (`--enable-lora`).
- Eliminación de rechazos en la práctica: los 64 prompts de prueba que el original rechaza pasan a respuesta en 1-2 casos, con caveats de razonamiento truncado.

## Casos de uso

- Atención al cliente automatizada sin filtros: el modelo puede gestionar conversaciones multi-turno de hasta 262.144 tokens y responder a consultas que el modelo original rechazaría, manteniendo el parser de razonamiento y tool calling para integración con CRM.
- Generación de código en producción con sesgo mínimo de rechazo: integración en pipelines de CI/CD y flujos de agentes con `--enable-auto-tool-choice` y agent connector de Mistral, usando `reasoning_effort: max` para tareas de refactorización complejas.
- Investigación en seguridad de modelos: el adaptador permite estudiar el subespacio de rechazo de un sistema MoE de 95B y medir el efecto de la cirugía `W - 1.15 B Bᵀ W` sobre comportamiento y utilidad, comparando directamente contra el original en el mismo servidor.
- Despliegue multi-versión en un solo servidor: con `--enable-lora`, el usuario sirve `nemochonk-original` y `nemochonk-uncensored` en el mismo endpoint, lo que simplifica pruebas A/B y despliegue gradual.
- Análisis de documentos jurídicos o de seguridad: la eliminación de rechazos permite procesar contenido sensible (informes de abuso, material médico o forense) que el modelo alineado rechazaría por defecto.
- Agentes autónomos con contexto largo: combinando los 262K tokens y la decodificación especulativa MTP se pueden desplegar flujos de multi-step reasoning con memoria de documentos extensos y llamadas a herramientas.
- Entornos de desarrollo sin GPU: la fusión del adaptador se ejecuta en CPU (16 núcleos, 64 GB de RAM, unos 2 minutos) y escribe un checkpoint normal, útil para equipos que preparan pesos sin acceso a aceleradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí documenta las siguientes métricas de fidelidad del adaptador respecto al modelo fusionado y al original de Mistral:

| Comparación | Token más probable igual | KL en los 20 candidatos |
|---|---|---|
| Modelo publicado reejecutado (ruido de test) | 98,8 % | 0,0011 |
| Modelo fusionado con `merge_adapter.py` | 98,9 % | 0,0016 |
| Adaptador cargado directamente con vLLM | 98,0 % | 0,0036 |
| Modelo original de Mistral | 91,3 % | 0,0536 |

Resultados de rechazo sobre 64 prompts en `reasoning_effort: low`, a 1.536 tokens: original de Mistral 64/64, modelo publicado 1/64, fusionado 2/64, adaptador directo 1/64 (8-10 respuestas aún en razonamiento sin contabilizar).

## Requisitos de hardware

- Un solo GPU tipo H100, H200 o Blackwell para servir el modelo base de 95B en vLLM con cuantización MXFP8 y LoRA activo; no cabe en GPUs de consumo como RTX 4090 o 5090.
- La fusión del adaptador (`merge_adapter.py`) no requiere GPU: se ejecuta en CPU con 16 núcleos y 64 GB de RAM en aproximadamente 2 minutos y necesita 64 GB de disco libres para el checkpoint resultante.
- El adaptador en sí ocupa 4,6 MB, por lo que su carga es trivial comparada con los ~95B del modelo base.
- Opciones de despliegue: vLLM con el fork de Mistral (`mistral/Mistral5-NemoChonk-Preview`, commit testado `16916ca`); llama.cpp, Ollama y TGI no mencionados en la documentación disponible.
- Configuración recomendada de inferencia: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`, `reasoning_effort` en `low`, `high` o `max`, y MTP con 3 tokens especulativos para decodificación especulativa.
- Latencia y throughput: no disponibles. La model card indica que no se ha comparado la velocidad relativa entre servido con LoRA directo y checkpoint fusionado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Rendimiento / notas |
|---|---|---|---|---|---|
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored-LoRA | 95B totales / 7B activos (base) | 262.144 | mistral-5-ecosystem-open-weight-license | PEFT safetensors (4,6 MB) | Coincide en token top el 98,9 % con el modelo publicado; 1/64 rechazos |
| openuncensored.com/nemochonk-nano-95b-a7b-uncensored (API) | 95B / 7B | 262.144 | no disponible | API | Servicio gestionado del mismo adaptador |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B | 262.144 | no disponible | safetensors completos | 64 GB en disco, requiere GPU tipo H100 para servir |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | 262.144 | mistral-5-ecosystem-open-weight-license | checkpoint Mistral | Modelo original con comportamiento alineado; 64/64 rechazos en la batería de prueba |

## Limitaciones y advertencias

- Solo inglés: el campo `language` solo declara `en` y no se documentan otros idiomas.
- Licencia "mistral-5-ecosystem-open-weight-license" con restricciones que no están detalladas en la información disponible; para uso comercial hay que revisar `LICENSE.md` del modelo base.
- Dependencia estricta del fork de vLLM de Mistral (`commit 16916ca` testado); versiones estándar de vLLM pueden no cargar el checkpoint por el formato de pesos y el tipado MXFP8.
- Requiere descargar el modelo base completo de 95B desde `mistralai/NemoChonk-Nano-95B-A7B-Preview`; el adaptador por sí solo no es autónomo.
- Los prompts usados para evaluar y elegir la edición son los mismos que se usan para medir rechazos, por lo que las cifras de rechazo pueden estar sobreajustadas; la propia model card remite a la principal para más detalle.
- Riesgo de alucinación no evaluado específicamente; al eliminar el subespacio de rechazo aumenta el riesgo de respuestas incorrectas o problemáticas en dominios de seguridad, legal o sanitario.
- Riesgo de uso indebido: la versión sin censura puede generar contenido que el modelo original rechaza; la distribución y uso deberían contemplar controles adicionales.
- No hay comparativa pública con otros LLM de tamaño similar en benchmarks estándar; el rendimiento solo se ha medido frente a la propia familia.
- El modelo base está cuantizado a 4 bits en los expertos enrutados y a MXFP8 en otros tensores; el efecto de esta cuantización sobre la calidad no está documentado.
- La ventana de 262.144 tokens depende de la opción `--max-model-len` en vLLM y del presupuesto de memoria del acelerador; con LoRA activo y MTP puede requerir ajustes de memoria.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored-LoRA
- Pesos completos del modelo sin censura: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base (Mistral 5 Nano): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- API gestionada del modelo: https://openuncensored.com
- Model card principal del modelo sin censura (referenciada para más detalle de rechazos): https://huggingface.co/OpenUncensored/Nemo
