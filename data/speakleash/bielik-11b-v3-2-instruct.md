# speakleash/Bielik-11B-v3.2-Instruct

## Resumen

Bielik-11B-v3.2-Instruct es un modelo de lenguaje de 11.168.796.672 parametros (aproximadamente 11,17 mil millones) desarrollado por SpeakLeash, un proyecto polaco de IA abierta centrado en la creacion de modelos y corpus en lengua polaca. Se trata de la version afinada para instrucciones (Instruct) del modelo base Bielik-11B-v3-Base-20250730, y esta disenado para generacion de texto conversacional y tareas de razonamiento multilingue, con especial enfasis en polaco e ingles, aunque declara soporte para mas de cuarenta idiomas.

El modelo emplea la arquitectura Llama (tag `llama` en Hugging Face) y se distribuye en formato safetensors bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales de atribucion mas alla de las habituales de dicha licencia. Su relevancia radica en que ofrece un modelo de ~11B con cobertura multilingue amplia, incluido el castellano, con pesos abiertos y compatibilidad con ecosistemas de despliegue como transformers, vLLM y text-generation-inference.

La ficha se basa en la informacion disponible en la model card de Hugging Face; los datos no publicados se indican explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 11.168.796.672 (~11,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (formato nativo safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | Multilingue: pl, en, es, de, fr, it, pt, nl, ru, uk, cs, sk, sl, hr, sr, bs, bg, mk, ro, hu, el, tr, ar, he, fa, hi, id, vi, ja, ko, zh, ka, kk, az, hy, be, ca, cy, eu, fo, gd, gl, ga, is, la, lb, lt, lv, mt, cnr, hbs, sq, et, fi, da, no, sv |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | speakleash/Bielik-11B-v3-Base-20250730 |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Tamano del repositorio | 22,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama, con 11.168.796.672 parametros. La informacion disponible no detalla la configuracion interna (numero de capas, dimension oculta, cabezas de atencion, tipo de atencion) ni el regimen de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF/DPO o tecnicas de alineacion). El tag `decision-model` sugiere un ajuste orientado a toma de decisiones o instrucciones, pero no se aportan detalles tecnicos sobre el proceso.

El modelo base Bielik-11B-v3-Base-20250730 fue entrenado por SpeakLeash, proyecto conocido por construir corpus abiertos en polaco. No se dispone de informacion sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento e instrucciones generales (modelo Instruct).
- Soporte multilingue amplio: mas de cuarenta idiomas declarados, con enfasis en polaco e ingles y cobertura de castellano.
- Tag `decision-model`, que apunta a capacidades orientadas a toma de decisiones o seleccion de opciones (sin detalle tecnico disponible).
- Compatibilidad con text-generation-inference y vLLM (tags del repositorio).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en polaco y castellano: el modelo puede gestionar conversaciones multi-turno en ambos idiomas gracias a su entrenamiento multilingue, adecuado para empresas con clientela en Europa central y meridional.
- Generacion de contenido editorial: redaccion y resumen de textos en polaco, castellano e ingles, aprovechando la cobertura idiomatica declarada.
- Traduccion asistida entre polaco, castellano e ingles: util para equipos que necesitan borradores de traduccion con un modelo de pesos abiertos y licencia permisiva.
- Asistencia en documentacion tecnica multilingue: generacion de manuales y guias en varios idiomas europeos con un unico modelo desplegado.
- Clasificacion y toma de decisiones textuales: el tag `decision-model` sugiere uso en tareas de seleccion entre opciones o enrutamiento de consultas (requiere validacion empirica).
- Prototipado rapido en investigacion: al ser Apache 2.0 y ~11B, permite experimentacion academica sin restricciones de licencia comercial.
- Despliegue en infraestructura propia: compatible con vLLM y TGI, adecuado para entornos que exigen inferencia on-premise por motivos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 22,3 GB solo para pesos (coincide con el tamano del repositorio), mas overhead de activaciones y cache KV; en la practica se recomienda 24-32 GB o mas.
- Cuantizacion a 8 bits: ~11-12 GB de pesos; a 4 bits: ~6-7 GB, aunque no se confirman cuantizaciones oficiales en la informacion disponible.
- GPU recomendadas: A100 40/80 GB, H100, L40S para FP16; RTX 4090 (24 GB) puede alojar el modelo en FP16 con margen ajustado o en cuantizacion.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) en FP16 con contexto limitado, o en cuantizacion en GPUs de 12-16 GB (no confirmado oficialmente).
- Opciones de despliegue: transformers, vLLM, text-generation-inference (tags del repositorio); llama.cpp/Ollama no confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bielik-11B-v3.2-Instruct | ~11,17B | no disponible | Apache 2.0 | Gated en Hugging Face |
| Mistral 7B Instruct | ~7,2B | 32k (segun version) | Apache 2.0 | Abierto |
| Llama 3.1 8B Instruct | ~8B | 128k | Llama 3.1 Community | Gated |
| Bielik-11B-v2.3-Instruct (version anterior) | ~11B | no disponible | Apache 2.0 | Gated |

La comparativa con Mistral 7B y Llama 3.1 8B se ofrece como referencia de categoria (modelos abiertos de 7-11B); no se dispone de datos de rendimiento comparativo del Bielik v3.2 en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado mayoritariamente en polaco e ingles, puede presentar sesgos culturales y linguisticos hacia esos idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos de esta escala; no se aportan evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada; la calidad en idiomas distintos del polaco e ingles puede ser inferior pese a la cobertura declarada.
- Licencia Apache 2.0: permite uso comercial, pero el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Uso en produccion: al no haber benchmarks publicados, se recomienda evaluacion empirica propia antes de desplegar en entornos criticos.
- Fecha de creacion del repositorio (2026-11-07): verificar que la version y los pesos corresponden a la revision esperada.

## Enlaces

- Hugging Face: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3-Base-20250730
- Proyecto SpeakLeash: https://speakleash.org
- Paper referenciado (arxiv:2612.10041): https://arxiv.org/abs/2612.10041
