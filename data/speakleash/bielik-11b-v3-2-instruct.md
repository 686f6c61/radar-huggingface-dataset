# speakleash/Bielik-11B-v3.2-Instruct

## Resumen

Bielik-11B-v3.2-Instruct es un modelo de lenguaje de 11.168.796.672 parámetros desarrollado por SpeakLeash, un proyecto polaco de IA abierta centrado en la creación de modelos competitivos para polaco y otras lenguas europeas. Se trata de un ajuste fino (fine-tune) supervisado del modelo base speakleash/Bielik-11B-v3-Base-20250730, orientado a instrucciones y conversación, y publicado bajo licencia Apache 2.0.

El modelo resuelve la necesidad de un LLM abierto de tamano medio (11B) con cobertura real de polaco y una amplia lista de idiomas europeos y de otras familias (hasta 60 códigos ISO declarados, incluyendo castellano, catalán, gallego y euskera). Su relevancia actual radica en que ofrece una alternativa de pesos abiertos, con compatibilidad con transformers, safetensors, vLLM y text-generation-inference, para despliegues en producción donde el multilingüismo europeo y la licencia permisiva son requisitos.

El modelo está etiquetado como "decision-model" y "conversational", lo que sugiere un ajuste orientado a toma de decisiones y diálogo estructurado. El repositorio ocupa 22,3 GB y el acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (etiqueta `llama` en el repo) |
| Parametros totales | 11.168.796.672 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no confirmadas en la informacion) |
| Idiomas soportados | Multilingue: pl, en, es, ca, gl, eu, de, fr, it, pt, nl, da, sv, no, fi, is, et, lv, lt, cs, sk, sl, hr, sr, bs, bg, ro, hu, el, tr, uk, ru, be, mk, sq, ar, hy, az, zh, ja, ko, kk, hi, id, fa, vi, he, ka, cy, ga, gd, lb, mt, la, fo, cnr, hbs y otros |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un transformer con arquitectura de la familia llama, con 11.168.796.672 parámetros totales. Se trata de un ajuste fino del modelo base speakleash/Bielik-11B-v3-Base-20250730, que a su vez forma parte de la tercera generación de la familia Bielik. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon técnicas de RLHF, DPO o preferencia alineada.

La ficha oficial de Hugging Face etiqueta el modelo como "decision-model" y "conversational", lo que apunta a un ajuste de instrucciones orientado a diálogo y a tareas de decisión estructurada. No se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, SSM híbrido, etc.) en la informacion disponible.

## Capacidades

- Generación de texto conversacional multi-turno en polaco, inglés y una amplia lista de idiomas europeos y asiáticos.
- Ajuste a instrucciones (instruct) para tareas de seguimiento de directrices y formato.
- Capacidad multilingüe declarada en más de 60 códigos ISO, con cobertura nativa de castellano, catalán, gallego y euskera.
- Orientación a "decision-model": uso previsto en tareas de toma de decisiones estructuradas y razonamiento guiado.
- Compatibilidad con text-generation-inference (TGI) y vLLM, lo que habilita despliegues en producción con batching continuo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, visión o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atención al cliente en polaco y otras lenguas europeas: el modelo puede gestionar conversaciones multi-turno en polaco, castellano, catalán, gallego o euskera, lo que lo hace adecuado para mercados multilingües dentro de la UE sin necesidad de desplegar un modelo distinto por idioma.
- Generación y revisión de documentación técnica en polaco: su ajuste instruct y su cobertura del polaco permiten redactar, resumir y reescribir documentación corporativa con terminología local.
- Traducción asistida entre lenguas europeas: la lista declarada de idiomas (es, ca, gl, eu, pl, de, fr, it, pt, etc.) permite usar el modelo como motor de traducción o de posedición en pipelines internos.
- Clasificación y toma de decisiones estructuradas: la etiqueta "decision-model" sugiere su uso en tareas de enrutamiento, triaje o selección entre opciones con formato controlado.
- Asistente de código en entornos polacos: aunque no se documenta un rendimiento específico en código, el ajuste instruct permite generar y explicar fragmentos en inglés y polaco para equipos de desarrollo locales.
- Despliegue en infraestructura propia con vLLM o TGI: al publicarse en safetensors y ser compatible con TGI y vLLM, encaja en plataformas de inferencia autoalojadas con licencia Apache 2.0, sin restricciones de uso comercial.
- Investigación en multilingüismo europeo: su cobertura de lenguas de bajos recursos (fo, gd, lb, mt, cnr, hbs) lo hace útil como objeto de estudio y como baseline en evaluaciones comparativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 22,3 GB solo para pesos, más overhead de KV cache; se recomienda un mínimo de 24 GB y, para contexto largo, 40-48 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 11-12 GB de pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 6-7 GB de pesos (la disponibilidad de GGUF/AWQ/GPTQ no está confirmada en la informacion).
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para producción; RTX 4090 24 GB para FP16 ajustado o cuantización de 8 bits.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 con contexto moderado y en GPUs de 12-16 GB si se emplean cuantizaciones de 4-8 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp/Ollama no confirmados en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas destacados | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-11B-v3.2-Instruct | 11,17B | no disponible | Apache 2.0 | pl, en, es, ca, gl, eu y +50 | Hugging Face (gated) |
| Bielik-11B-v3-Base-20250730 | no disponible | no disponible | no disponible | pl, en y multilingue | Hugging Face |
| Alternativas de 11B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoria, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede afectar a pipelines automatizados de CI/CD.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad ni de tasa de alucinación en la informacion disponible.
- Sesgos conocidos: no se documentan análisis de sesgo en la informacion proporcionada; al estar entrenado con foco en polaco y lenguas europeas, puede presentar un sesgo cultural y lingüístico hacia esos dominios.
- Limitaciones de contexto: la longitud de contexto no está declarada, por lo que no se puede garantizar su comportamiento en tareas de contexto largo.
- Cobertura desigual entre idiomas: aunque se declaran más de 60 idiomas, la calidad relativa por idioma no está documentada y probablemente sea inferior en lenguas de bajos recursos (fo, gd, lb, mt, cnr, hbs) frente a polaco e inglés.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del acceso gated y las del modelo base.
- Ausencia de datos de benchmarks: no se han publicado resultados en la informacion disponible, lo que impide validar su rendimiento frente a alternativas antes de un despliegue en producción.
- No se documenta soporte explícito de tool calling, agentes o modo thinking, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3-Base-20250730
- Organización SpeakLeash en Hugging Face: https://huggingface.co/speakleash
- Proyecto SpeakLeash: no disponible en la informacion proporcionada
- Paper técnico: no disponible en la informacion proporcionada
- Repositorio de código: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
