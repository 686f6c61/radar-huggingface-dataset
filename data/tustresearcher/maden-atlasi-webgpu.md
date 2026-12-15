# TUSTResearcher/Maden-Atlasi-WebGPU

## Resumen

Maden-Atlasi-WebGPU es un adaptador LoRA en formato GGUF, desarrollado por TUSTResearcher, que permite ejecutar en el navegador un modelo especializado en ingeniería de minas en turco. Se construye sobre el modelo base BILGEM-AI/Bilge-9B-base (con pesos cuantizados Q4_K_M del repositorio OrkhonAI/Orkhon-Bilge-9B-base-GGUF) y aplica el adaptador Maden Atlası v1 en precisión F32 en tiempo de ejecución mediante wllama y llama.cpp sobre WebGPU. El objetivo es ofrecer inferencia local y privada —las preguntas y respuestas no salen del equipo del usuario— en un dominio técnico concreto.

La relevancia de este modelo radica en su enfoque de despliegue: no requiere servidor, GPU dedicada ni conexión permanente, y verifica la integridad de los archivos descargados mediante SHA-256. El repositorio pesa 0,2 GB porque solo contiene el adaptador LoRA (189 MB en F32) y los metadatos; el modelo base (5,53 GB en Q4_K_M) se descarga desde un commit fijado del repositorio de OrkhonAI. Es una versión experimental v1 publicada el 15 de diciembre de 2026, con licencia Bilge Community License 1.0 y soporte exclusivo para turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Bilge-9B-base; adaptador LoRA sobre el base) |
| Parametros totales | No disponible (el modelo base se denomina Bilge-9B, pero no se confirma el recuento exacto) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en Q4_K_M (aprox. 4,9 bits/peso); LoRA en F32 sin cuantizar; se mencionan Q3 y Q2 como opciones de menor calidad |
| Idiomas soportados | Turco (tr) |
| Licencia | Bilge Community License 1.0 (license: other) |
| Formato de pesos | GGUF (base y adaptador LoRA); el adaptador se aplica en tiempo de ejecucion sobre el base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) entrenado sobre BILGEM-AI/Bilge-9B-base, un transformer de la familia Bilge. El adaptador se distribuye en GGUF F32 (189 MB) y se aplica en tiempo de ejecución sobre los pesos base cuantizados Q4_K_M (5,53 GB), sin fusionarlos. El autor justifica esta decisión: fusionar el LoRA con los pesos Q4 y recuantizar eliminaría gran parte del ajuste fino en la rejilla de 4 bits.

El entrenamiento se orienta a preguntas de ingeniería de minas en turco, con un patrón de prompt específico que instruye al modelo a responder siempre en turco, usar terminología y unidades correctas, señalar datos faltantes y no inventar fuentes. El tokenizador del base emplea el preprocesado `bilge`, que wllama 4.0.0 no reconoce; por ello la aplicación convierte el texto a identificadores de token en JavaScript, validado contra el tokenizador de referencia en 921 textos (769 de texto y 152 de espacios). No se añade BOS y la respuesta termina con el token `<|im_end|>`. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto en turco especializada en ingeniería de minas (flotación, minería a cielo abierto, ángulos de talud, etc.).
- Ejecución local en navegador mediante WebGPU, wllama y llama.cpp, sin envío de datos a servidores externos.
- Aplicación en tiempo de ejecución de un adaptador LoRA F32 sobre pesos base cuantizados, preservando el ajuste fino.
- Verificación de integridad de los archivos descargados (tamaño y SHA-256 del primer 8 MiB del base; SHA-256 completo del LoRA).
- Caché de archivos en el almacenamiento privado del navegador (OPFS) para evitar descargas repetidas.
- Tokenización en cliente en JavaScript compatible con el preprocesado `bilge` del modelo base.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Consulta técnica de ingeniería de minas en navegador: un ingeniero puede formular preguntas sobre flotación o ángulos de talud y obtener respuestas en turco sin instalar software ni enviar datos a la nube, gracias a la ejecución WebGPU en el propio equipo.
- Formación y estudio en entornos con conectividad limitada: al cachear los archivos en OPFS tras la primera descarga, el modelo funciona sin conexión en equipos con GPU integrada, útil para estudiantes en campo o zonas remotas.
- Prototipado rápido de asistentes de dominio: desarrolladores pueden integrar el adaptador en aplicaciones web estáticas (como la demo en GitHub Pages) para validar flujos de pregunta-respuesta antes de invertir en infraestructura de servidor.
- Evaluación de despliegue en el borde: sirve como caso de estudio de inferencia LLM en navegador con WebGPU, midiendo latencia (1,4–2,6 tokens/s en Intel UHD Graphics gen-12lp) y consumo de memoria en equipos de consumo.
- Demostración de privacidad por diseño: el modelo ilustra un patrón donde ni preguntas ni respuestas abandonan el dispositivo, relevante para organizaciones con requisitos de confidencialidad en documentación técnica.
- Aplicaciones educativas interactivas: puede incrustarse en páginas web de formación minera como asistente de consulta puntual, con la advertencia de que no debe usarse para decisiones de seguridad en campo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta mediciones de rendimiento en navegador:

| Medida | Valor |
|---|---|
| Entorno | Windows 11, 16 GB RAM, Intel UHD Graphics (gen-12lp), Chrome WebGPU, un hilo |
| Capas transferidas a GPU | 37/37 |
| Carga de base y LoRA desde archivo local | 30,7 s |
| "Flotasyon nedir?" | 48 tokens de prompt, 38 de respuesta, 27,1 s |
| "Açık ocak madenciliğinde basamak şev açısı neye göre seçilir?" | 54 tokens de prompt, 48 de respuesta, 18,8 s |
| Rendimiento aproximado | 1,4–2,6 tokens/s |

El autor señala que la primera respuesta no fue correcta (afirmó que la flotación no enriquece el mineral) y la segunda fue razonable. En GPU discretas se espera mayor velocidad, pero no se ha medido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base Q4_K_M pesa 5,53 GB y el LoRA 189 MB, por lo que se requiere capacidad de almacenamiento y memoria suficiente para cargar ambos (el autor indica que la versión BF16 del base ocupa 18 GB).
- GPU recomendadas: no se especifican; la medición se realizó con una GPU integrada Intel UHD Graphics (gen-12lp). Se espera mejor rendimiento en GPU discretas, pero no se ha medido.
- Compatibilidad con GPU de consumo: sí, cabe en equipos con 16 GB de RAM y GPU integrada según la medición del autor; no se detallan modelos concretos de GPU dedicada.
- Opciones de despliegue: navegador con WebGPU mediante wllama y llama.cpp; el adaptador también se publica como pesos PEFT en el repositorio Maden-Atlasi.
- Latencia y throughput: 1,4–2,6 tokens/s en el entorno medido; carga local de 30,7 s; la primera descarga depende de la conexión del usuario.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de la misma categoría (especialización en ingeniería de minas en turco o despliegue WebGPU en navegador).

## Limitaciones y advertencias

- El propio autor advierte que el modelo puede generar información técnica incorrecta e interrumpir cálculos; no deben basarse en sus salidas decisiones de seguridad en campo, ventilación, sostenimiento ni producción.
- En la medición reportada, la primera respuesta fue incorrecta (afirmó que la flotación no enriquece el mineral).
- Solo soporta turco; no se documenta multilingüismo.
- Longitud de contexto no disponible; no se especifica el límite de tokens de entrada.
- Licencia Bilge Community License 1.0 con restricciones que deben revisarse en LICENSE, NOTICE y TRADEMARK.md antes de uso comercial.
- El trabajo es independiente y no es una versión oficial de TÜBİTAK BİLGEM ni cuenta con su aprobación.
- Es una versión experimental v1; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- El adaptador no se fusiona con el base; requiere descargar por separado el modelo base Q4_K_M (5,53 GB) desde un commit fijado de OrkhonAI.
- El tokenizador no es compatible con wllama 4.0.0 de forma nativa y depende de una implementación JavaScript validada en 921 textos.
- Riesgo de alucinación en fuentes: el prompt de entrenamiento instruye a no inventar fuentes, pero no hay garantía de cumplimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TUSTResearcher/Maden-Atlasi-WebGPU
- Adaptador PEFT y model card: https://huggingface.co/TUSTResearcher/Maden-Atlasi
- Demo en navegador: https://kilickursat.github.io/Bilge-Maden/
- Modelo base GGUF (OrkhonAI): https://huggingface.co/OrkhonAI/Orkhon-Bilge-9B-base-GGUF
- Modelo base (BILGEM-AI): https://huggingface.co/BILGEM-AI/Bilge-9B-base
- wllama (librería WebGPU/llama.cpp): https://github.com/ngxson/wllama
- Licencia Bilge: https://bilge.gov.tr/license
- Registro de cambios: https://huggingface.co/TUSTResearcher/Maden-Atlasi-WebGPU/blob/main/CHANGES.md
