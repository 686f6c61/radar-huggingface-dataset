# Tree-AI-lab/kouman-edge-1b

## Resumen

Kouman-edge-1b es un modelo de generacion de texto de 1.235.814.400 parametros (aproximadamente 1,2 mil millones) desarrollado por Tree-AI-lab, un laboratorio centrado en IA para lenguas de Costa de Marfil. Se construye como un ajuste fino del modelo base meta-llama/Llama-3.2-1B, orientado especificamente a escenarios de inferencia en el borde (edge computing) y dispositivos moviles, con especial atencion a las lenguas baoule (bci) y dioula (dyu), ademas de frances e ingles.

El modelo aborda un problema concreto: la practicamente nula representacion de lenguas minoritarias de Africa Occidental en los LLM comerciales. Al partir de una arquitectura Llama 3.2 de 1B, mantiene un coste computacional bajo que permite su despliegue en telefonos, Raspberry Pi o dispositivos con recursos limitados, mientras incorpora capacidades multilingues para bci y dyu.

Su relevancia actual reside en la combinacion de tres factores: tamano reducido para edge, licencia propia (kouman-license-1.0) pensada para uso comunitario, y publicacion en multiples formatos (ONNX, safetensors, GGUF con imatrix) que facilitan su integracion en llama.cpp y stacks moviles. El acceso esta restringido (gated) en Hugging Face y requiere aceptar las condiciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2-1B) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama 3.2-1B, 128k, no confirmada por el autor) |
| Tipos de cuantizacion | GGUF (incluye variante con imatrix); safetensors en precision original; ONNX |
| Idiomas soportados | Baoule (bci), dioula (dyu), frances (fr), ingles (en) |
| Licencia | kouman-license-1.0 (licencia propia, acceso gated) |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2-1B, con atencion por grupos (GQA) y las optimizaciones propias de la familia Llama 3.2 para modelos pequenos. No se dispone de informacion publica sobre el numero de tokens de ajuste fino, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card no detalla estos extremos en la informacion disponible.

El aspecto tecnico mas destacable es la publicacion de pesos en ONNX, safetensors y GGUF con cuantizacion imatrix, lo que indica un trabajo deliberado de optimizacion para inferencia en el borde. La presencia de la etiqueta "endpoints_compatible" sugiere compatibilidad con la API de Hugging Face Inference Endpoints, y la de "llama-cpp" confirma soporte para llama.cpp, lo que habilita despliegues en movil y escritorio sin GPU dedicada.

## Capacidades

- Generacion de texto conversacional en baoule, dioula, frances e ingles.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 1B parametros.
- Generacion de codigo y matematicas a nivel basico (heredado de Llama 3.2-1B, sin ajuste especifico confirmado).
- Soporte multilingue para las cuatro lenguas declaradas, con enfasis en las dos lenguas marfileñas.
- Inferencia en el borde: compatible con llama.cpp, ONNX Runtime y despliegue en dispositivos moviles.
- No se confirma soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes conversacionales offline en zonas con conectividad limitada: el modelo puede ejecutarse en un telefono Android via llama.cpp o MLC, ofreciendo respuestas en baoule o dioula sin depender de la nube, algo critico en areas rurales de Costa de Marfil.
- Traduccion y mediacion linguistica frances-dioula-baoule: util en servicios publicos, sanidad y educacion donde la barrera idiomatica es un obstaculo real, con la ventaja de que el modelo cabe en un dispositivo portatil.
- Educacion y alfabetizacion digital: aplicaciones de aprendizaje de lenguas locales que aprovechan el ajuste fino del modelo en bci y dyu para generar ejercicios, cuentos o material didactico.
- Atencion al cliente de bajo coste para pymes locales: despliegue en una Raspberry Pi o mini-PC con respuestas en frances e ingles, sin necesidad de infraestructura GPU.
- Prototipado rapido de productos de IA para ONGs y administraciones: el formato ONNX y GGUF permite integrar el modelo en pipelines existentes con esfuerzo minimo.
- Investigacion linguistica: generacion de corpus sinteticos y pruebas de modelos en lenguas de bajos recursos, sirviendo como linea base para futuros trabajos en bci y dyu.
- Kioscos interactivos o terminales de informacion turistica en Costa de Marfil, con inferencia local y sin latencia de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en FP16 (safetensors); en torno a 0,8-1,0 GB en cuantizacion GGUF Q4_K_M; cerca de 0,6 GB en Q4_0.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (GTX 1650, RTX 3050); para cuantizaciones Q4 basta con 2 GB.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna e incluso iGPU con memoria unificada suficiente.
- Despliegue en CPU: viable con llama.cpp y ONNX Runtime; tambien en dispositivos moviles (Android/iOS) mediante llama.cpp o MLC LLM.
- Opciones de despliegue: llama.cpp, Ollama, ONNX Runtime, Hugging Face Inference Endpoints (etiqueta endpoints_compatible), TGI no confirmado.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera un throughput de decenas de tokens por segundo en CPU moderna y centenares en GPU de consumo, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kouman-edge-1b | 1,24B | No disponible | bci, dyu, fr, en | kouman-license-1.0 (gated) | Hugging Face (gated), GGUF/ONNX |
| meta-llama/Llama-3.2-1B | 1,24B | 128k | multilingue (8 oficiales) | Llama 3.2 Community License | Hugging Face (gated) |
| Qwen2.5-1.5B | 1,54B | 32k | multilingue amplio | Apache 2.0 | Hugging Face, abierto |
| Gemma 2 2B | 2,6B | 8k | multilingue | Gemma Terms of Use | Hugging Face (gated) |

Kouman-edge-1b se diferencia por su especializacion en lenguas marfileñas y su publicacion en ONNX y GGUF con imatrix, mientras que los modelos comparables no cubren bci ni dyu de forma especifica. Frente a Qwen2.5-1.5B, la licencia de kouman es mas restrictiva y el acceso esta limitado, pero el ajuste linguistico es su ventaja competitiva.

## Limitaciones y advertencias

- Riesgo elevado de alucinacion: con 1,2B parametros y ajuste fino sobre lenguas de bajos recursos, la fidelidad factual puede ser baja, especialmente en bci y dyu.
- Sesgos desconocidos: no se documenta la composicion del dataset de ajuste fino, por lo que no se pueden evaluar sesgos de genero, etnicos o dialectales.
- Cobertura limitada de contexto: aunque el modelo base soporta 128k, no se confirma que el ajuste fino preserve esa ventana; en la practica conviene asumir contextos cortos.
- Licencia kouman-license-1.0: es una licencia propia no estandar; es imprescindible revisar los terminos antes de uso comercial, ya que puede imponer restricciones adicionales a las de Llama 3.2.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la integracion automatizada.
- Idiomas: fuera de bci, dyu, fr y en, el rendimiento no esta garantizado y probablemente sea deficiente.
- Tamano del repo (41 GB): incluye multiples formatos y cuantizaciones; conviene descargar solo el artefacto necesario.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad que permita comparar rigurosamente con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tree-AI-lab/kouman-edge-1b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales del autor Tree-AI-lab.
