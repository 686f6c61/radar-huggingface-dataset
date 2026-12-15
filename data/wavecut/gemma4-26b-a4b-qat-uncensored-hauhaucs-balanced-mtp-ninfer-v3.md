# WaveCut/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-v3

## Resumen

Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-v3 es un artefacto de inferencia empaquetado por el usuario WaveCut para su fork NInfer-all, construido sobre el modelo HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP. Se trata de una variante de Gemma 4 de 26.000 millones de parametros totales con arquitectura MoE (4.000 millones activos, de ahi "A4B"), cuantizada con QAT (quantization-aware training) y con los rechazos eliminados ("uncensored"), en la variante "Balanced" del autor original. El artefacto integra en un unico paquete el modelo cuantizado en formato GGUF propietario de NInfer, el cabezal MTP (multi-token prediction) para decodificacion especulativa y el proyector de vision multimodal.

El modelo es relevante porque combina tres piezas habitualmente separadas: un MoE multimodal con vision, decodificacion especulativa mediante MTP y cuantizacion QAT que preserva los bloques ggml originales sin recuantizar. El autor lo desarrolla y mide sobre una RTX 3090, lo que lo situa en el segmento de inferencia local con GPU de consumo de gama alta. La licencia Gemma impone restricciones de uso comercial que deben revisarse antes de produccion.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no documentados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4), con atencion de ventana deslizante y atencion completa, torre de vision y cabezal MTP |
| Parametros totales | 26B (segun el identificador del modelo) |
| Parametros activos | 4B (segun el identificador "A4B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal); Q4_K, Q6_K, Q8_0, Q5_0 y FP32 por componente; drafter en Q4_0; proyector de vision en BF16/FP32 |
| Idiomas soportados | no disponible en los metadatos (la model card no los enumera) |
| Licencia | Gemma |
| Formato de pesos | GGUF (formatos propietarios de NInfer, con bloques ggml preservados byte a byte) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 con mezcla de expertos: 30 bloques de atencion (25 de ventana deslizante y 5 de atencion completa) y 128 expertos enrutados por bloque. La cuantizacion es mixta y por componente: Q, K y salida en Q4_K, V en Q6_K o Q4_K segun bloque, MLP denso con gate/up en Q4_K y down en Q8_0 o Q5_0, tabla de tokens y cabeza atada en Q6_K, y normas, router y escalas en FP32. El artefacto no recuantiza: cada matriz conserva los bloques ggml del release original en su propio formato y el motor los multiplica in situ.

El paquete incluye dos componentes adicionales. El primero es un drafter MTP de cuatro bloques y ancho 1024 que lee la propia KV cache del modelo para decodificacion especulativa (`--spec mtp`), creditado a los GGUFs de Gemma 4 de Unsloth y distinto del drafter QAT actual de Unsloth. El segundo es la torre de vision (`--vision`), con 27 bloques de ancho 1152, matrices BF16, normas FP32 y proyeccion de parches en BF16; sus 356 tensores coinciden byte a byte con el mmproj QAT de Google. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos figuran como no disponibles. La version de tokenizer del 2026-11-27 incorpora la remediacion de glitch-tokens de Google: al pedirle repetir 30 cadenas afectadas, el modelo reproduce 25 frente a 17 de la revision anterior, con los pesos identicos.

## Capacidades

- Generacion de texto y razonamiento, con canal de razonamiento separado cuando se activa el modo thinking.
- Procesamiento de imagen y video junto a texto (pipeline image-text-to-text), mediante la torre de vision incluida.
- Salida estructurada (structured output).
- Tool calling: las llamadas en el marcado de Gemma se devuelven como tool calls en formato OpenAI.
- Concurrencia de una a ocho peticiones con reutilizacion de prefijo de prompt, imagenes incluidas.
- Decodificacion especulativa con el cabezal MTP incluido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Variante "uncensored": los rechazos fueron eliminados respecto al modelo base.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: con la torre de vision y el MoE de 4B activos, el modelo puede analizar capturas, diagramas o fotogramas de video en una RTX 3090 sin depender de servicios en la nube.
- Automatizacion de agentes con tool calling: el modelo emite llamadas en el marcado de Gemma que NInfer-all traduce a tool calls OpenAI, lo que permite integrarlo en orquestadores de agentes existentes sin adaptadores propios.
- Generacion de codigo asistida en IDE o CI: la salida estructurada y el modo thinking permiten generar parches y explicaciones con formato controlado, aunque la licencia Gemma debe revisarse para uso comercial.
- Procesamiento de documentos con imagenes: extraccion de informacion de facturas, formularios o tablas escaneadas combinando entrada de imagen y texto en una sola peticion.
- Servicio de chat multi-turno con concurrencia: el soporte de una a ocho peticiones simultaneas con reutilizacion de prefijo reduce el coste de prompts largos repetidos, adecuado para atencion al cliente interna.
- Investigacion sobre decodificacion especulativa: el paquete MTP permite medir el impacto del drafter de cuatro bloques sobre throughput sin montar infraestructura adicional.
- Evaluacion de modelos sin censura en entornos controlados: la variante uncensored sirve para estudiar el comportamiento del modelo en dominios donde el base rechaza peticiones, siempre dentro de los terminos de la licencia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una medida cualitativa de la remediacion de tokenizer: repeticion exacta de 25 de 30 cadenas afectadas frente a 17 en la revision anterior, en modo greedy y con thinking desactivado. No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 53,4 GB en disco; el modelo principal en Q4_K_M con componentes Q6_K/Q8_0/FP32 y el proyector BF16 requieren una GPU con al menos 24 GB para cargar el conjunto completo, aunque la model card no publica una cifra exacta de VRAM en inferencia.
- GPU recomendadas: RTX 3090, donde el autor desarrollo y midio la familia; los builds para RTX 40 y RTX 50 compilan pero no estan medidos.
- GPU de consumo: si, cabe en una RTX 3090 de 24 GB segun el propio tag del modelo; no hay datos para GPUs de menos VRAM.
- Opciones de despliegue: exclusivamente NInfer-all (rama master de iamwavecut/ninfer-all), disponible en releases de GitHub o como imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream rechaza este archivo porque la familia Gemma 4 y los formatos `gguf_*` solo existen en ese fork. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-v3 | 26B totales / 4B activos | no disponible | Gemma | Solo NInfer-all | Paquete con MTP y vision; Q4_K_M |
| Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP (base) | 26B totales / 4B activos | no disponible | Gemma | Hugging Face | Release original de HauhauCS; sin empaquetado NInfer |
| Gemma 4 26B-A4B QAT de Google | 26B totales / 4B activos | no disponible | Gemma | Hugging Face | Version oficial con rechazos; el mmproj de vision coincide byte a byte con el de este paquete |
| Drafter MTP QAT de Unsloth | no disponible | no disponible | no disponible | Hugging Face | Alternativa al drafter incluido, que difiere del archivo actual de Unsloth |

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: el artefacto no carga en NInfer upstream ni en otros motores; requiere compilar el fork o usar su imagen Docker.
- Licencia Gemma: impone condiciones de uso, incluida la politica de uso prohibido; el uso comercial requiere revision legal previa.
- Variante uncensored: la eliminacion de rechazos incrementa el riesgo de generar contenido inapropiado o danoso; no es adecuada para exposicion directa a usuarios sin filtros adicionales.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad; como cualquier LLM, puede inventar hechos, y el modo thinking no garantiza correccion.
- Contexto e idiomas no documentados: la model card no publica la longitud de contexto ni la lista de idiomas, lo que impide planificar cargas de contexto largo o despliegues multilingues con datos firmes.
- Medidas de rendimiento ausentes: no hay cifras de throughput ni latencia; los builds para RTX 40 y RTX 50 no estan medidos.
- Tokenizer con glitch-tokens residuales: la remediacion reproduce 25 de 30 cadenas afectadas, no todas.
- Madurez del ecosistema: el proyecto depende de un fork mantenido por un solo autor que solicita patrocinio para costear GPU; riesgo de continuidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-NInfer-v3
- Modelo base: https://huggingface.co/HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de la torre de vision: https://github.com/iamwavecut/ninfer-all/commit/877fe16eff19734d19e86083d2e227048608af8c
- Modelo de referencia de tokenizer y plantilla: https://huggingface.co/google/gemma-4-26B-A4B-it
- Contacto del autor para patrocinio: https://selit.ski/#contact
