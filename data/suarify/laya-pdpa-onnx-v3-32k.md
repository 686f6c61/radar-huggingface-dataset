# Suarify/laya-pdpa-onnx-v3-32k

## Resumen

laya-pdpa-onnx-v3-32k es un clasificador de texto exportado a ONNX por Suarify a partir de Suarify/laya-pdpa-my-v3, un modelo base de la familia Laya orientado a la deteccion de exposicion a datos personales bajo la ley malasia de proteccion de datos (PDPA) en transcripciones de llamadas. El modelo formula diez preguntas tipadas por llamada: ocho clases binarias (nombre, direccion, correo, telefono, MyKad, tarjeta bancaria, OTP y datos de salud), una severidad ordenada y una eleccion sobre quien revelo la informacion.

Su relevancia no reside en la precision bruta sino en el despliegue: el modelo completo ocupa 602 MB (192 MB en cuantizacion q4f16), se ejecuta en ONNX Runtime Web dentro de una pestana de navegador y no requiere red, de modo que la transcripcion —que puede contener un numero de MyKad, una tarjeta y un OTP— nunca sale de la infraestructura del operador. Ademas, la salida es determinista y auditable entre auditorias, algo que un modelo alojado de terceros no garantiza.

El autor documenta con transparencia sus limites: sobre 51 conversaciones de validacion la precision global es del 83,1 % frente a una linea base de mayoria del 74,1 %, dos clases (tarjeta bancaria y OTP) no funcionan, y todo el entrenamiento se realizo con datos sinteticos sin llamadas reales etiquetadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base de la familia Laya (transformer) exportado a ONNX con `torch.onnx.export(dynamo=True)`, opset 18 y datos externos |
| Parametros totales | 322M en el checkpoint original; 150M tras podar el vocabulario de 256.000 a 32.000 tokens |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.000 tokens (segun el sufijo "32k" del identificador; no se detalla en la model card) |
| Tipos de cuantizacion | fp32 (602 MB), q4f16 (192 MB); fp16 no carga |
| Idiomas soportados | ms (malayo), en (ingles), zh (chino), ta (tamil) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con datos externos) |

## Arquitectura y entrenamiento

El modelo es una exportacion a ONNX del checkpoint Suarify/laya-pdpa-my-v3, un clasificador de transcripciones de llamadas para la PDPA malasia. La exportacion se realizo con `torch.onnx.export(dynamo=True)`, opset 18 y datos externos, y presenta una paridad frente al checkpoint original de 8,30e-05 de diferencia absoluta maxima de logits en lotes de 1, 3, 8 y 16. La rama q4f16 se obtuvo con `MatMulNBitsQuantizer`, que no cuantiza las operaciones `Gather`; por eso el equipo opto por podar el vocabulario antes de cuantizar.

El checkpoint base porta un vocabulario multilingue de 256.000 tokens que representaba el 61 % de los pesos (tabla de embeddings de 98 MB en fp32). La exportacion conserva 32.000 tokens elegidos solo con las particiones de entrenamiento y validacion, recortando la matriz de embeddings de 256.000 a 32.000 filas y reduciendo el modelo de 322M a 150M de parametros. El conjunto de tokens conservados es sensible al alfabeto: los ids por debajo de 32.000 contienen 28.564 tokens latinos pero solo 571 CJK y 27 tamil, de modo que se retienen todos los tokens CJK y tamil de un solo caracter y se mantiene el byte fallback para que ninguna entrada quede sin codificar. El tokenizador de este repositorio no es intercambiable con el del modelo base: los ids difieren y debe usarse el `tokenizer.json` incluido aqui.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card indica que todos los datos de entrenamiento son sinteticos y que ninguna llamada real ha sido etiquetada; las clases problematicas contaban con solo seis conversaciones de entrenamiento con la clase positiva. El corpus incluye 16 espacios de negativos dificiles disenados para ensenar al modelo a distinguir numeros de doce digitos que son tarjetas frente a identificadores de pedido o numeros de seguimiento.

## Capacidades

- Clasificacion de transcripciones de llamadas en diez preguntas tipadas por llamada: ocho clases binarias, una severidad ordenada y una eleccion de actor que revelo la informacion.
- Clases binarias cubiertas: `pdpa_name`, `pdpa_address`, `pdpa_email`, `pdpa_phone`, `pdpa_mykad`, `pdpa_bank_card`, `pdpa_credential_otp` y `pdpa_health`.
- Clase ordenada `pdpa_severity` (baja, media o superior) y clase de eleccion `pdpa_actor`.
- Precision frente a falsos positivos en las clases de digitos: distingue una tarjeta de un identificador de pedido, un numero de seguimiento o un importe de factura.
- Ejecucion determinista: misma entrada, misma salida, sin cambios por versiones del proveedor.
- Inferencia local y sin red, incluida la ejecucion en una pestana de navegador mediante onnxruntime-web.
- Multilingue en malayo, ingles, chino y tamil, con conjunto de tokens conservados especifico para cada alfabeto y byte fallback.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades de vision o audio: es un clasificador.

## Casos de uso

- Auditoria de cumplimiento PDPA en centros de llamadas: el modelo analiza transcripciones para marcar donde se revelan nombres, direcciones o numeros de identificacion, y la severidad y el actor permiten priorizar las llamadas que requieren revision humana. Al ejecutarse en local, la transcripcion no se transfiere a un tercero, lo que evita crear una exposicion adicional bajo la propia ley que se intenta cumplir.
- Despliegue en el navegador para agentes o supervisores: con el archivo q4f16 de 192 MB y onnxruntime-web, el analisis se realiza en la pestana del operador sin enviar audio ni texto a ningun servidor, util en entornos con politicas de datos estrictas.
- Arquitectura en cascada con regex: las expresiones regulares cubren correo, OTP, IC, tarjeta y telefono de forma gratuita y determinista (100 % en `pdpa_email` y 94,1 % en `pdpa_credential_otp` en el conjunto de prueba), y el modelo se reserva para nombre, direccion, severidad y actor, donde una pauta no puede decidir.
- Revision previa a la grabacion o al archivado: el clasificador actua como filtro de primera linea sobre lotes de transcripciones para separar las que contienen datos personales de las que no, y solo las primeras pasan a un revisor humano.
- Analisis de llamadas de verificacion de identidad: la clase `pdpa_mykad` obtiene 96,1 % frente al 76,5 % de una pagina de regex, porque el modelo penaliza los numeros de doce digitos que no son identificadores, lo que reduce el ruido en el informe de cumplimiento.
- Deteccion de divulgaciones de datos de salud: `pdpa_health` alcanza 92,2 % frente a una linea base de mayoria de 88,2 %, y puede integrarse en el flujo de gestion de reclamaciones para marcar conversaciones que mencionan condiciones medicas.
- Generacion de evidencia auditable: al ser determinista y estar en un archivo local, la misma transcripcion produce la misma clasificacion en dos auditorias separadas por meses, algo que un modelo alojado puede no garantizar si el proveedor actualiza sus pesos.

## Benchmarks y rendimiento

Resultados sobre 51 conversaciones retenidas, con una linea base de mayoria del 74,1 % y una precision global del 83,1 % en la variante q4f16 (85,3 % en fp32):

| Pregunta | Mayoria | Modelo | Ganancia |
|---|---|---|---|
| `pdpa_name` | 52,9 % | 94,1 % | +41,2 |
| `pdpa_severity` | 41,2 % | 62,7 % | +21,5 |
| `pdpa_address` | 82,4 % | 100,0 % | +17,6 |
| `pdpa_actor` | 41,2 % | 56,9 % | +15,7 |
| `pdpa_phone` | 82,4 % | 94,1 % | +11,7 |
| `pdpa_mykad` | 88,2 % | 96,1 % | +7,9 |
| `pdpa_email` | 88,2 % | 94,1 % | +5,9 |
| `pdpa_health` | 88,2 % | 92,2 % | +4,0 |
| `pdpa_credential_otp` | 88,2 % | 88,2 % | 0,0 (en el azar) |
| `pdpa_bank_card` | 88,2 % | 86,3 % | −1,9 (por debajo del azar) |

Variantes y latencia medida con una pregunta y 4 vCPU:

| Archivo | Tamano | Precision | Latencia (1 pregunta, 4 vCPU) |
|---|---|---|---|
| `onnx/model.onnx` | 602 MB | 85,3 % | 2005 ms |
| `onnx/model_fp16.onnx` | no disponible | no carga | no disponible |
| `onnx/model_q4f16.onnx` | 192 MB | 83,1 % | 2097 ms |

Paridad con el checkpoint original: 8,30e-05 de diferencia absoluta maxima de logits en lotes de 1, 3, 8 y 16. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks generales, dado que el modelo es un clasificador de dominio especifico.

## Requisitos de hardware

- Inferencia en CPU: el autor mide 2005 ms (fp32) y 2097 ms (q4f16) para una pregunta con 4 vCPU, lo que implica unos 20 segundos por llamada completa con diez preguntas, ya que cada pregunta requiere una pasada forward independiente.
- Tamano en disco y en memoria: 602 MB para el archivo fp32 y 192 MB para el q4f16; el modelo cabe en cualquier portatil moderno y en un movil de gama media-alta.
- GPU: no se documentan requisitos ni recomendaciones de GPU; el despliegue declarado es ONNX Runtime en CPU y onnxruntime-web.
- Cabe en GPU de consumo: si, aunque no es el escenario previsto; el modelo es lo bastante pequeno para ejecutarse en cualquier GPU consumer, pero la ventaja declarada es la ejecucion sin red en CPU y navegador.
- Opciones de despliegue: ONNX Runtime (Python, C++, Java), onnxruntime-web en el navegador y cualquier runtime compatible con ONNX opset 18 con datos externos. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un clasificador de este tipo.
- Latencia y throughput: no se publica throughput agregado; con diez pasadas por llamada y 2 segundos por pasada en 4 vCPU, una llamada completa ronda los 20 segundos en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-pdpa-onnx-v3-32k (q4f16) | 150M | 32k | 83,1 % global (51 conversaciones) | Apache-2.0 | ONNX en HF, ejecutable en navegador |
| Suarify/laya-pdpa-my-v3 | 322M | no disponible | no disponible (checkpoint original, paridad 8,30e-05) | no disponible | HF |
| Expresiones regulares (cascada propuesta) | no aplica | no aplica | 100 % en `pdpa_email`, 94,1 % en `pdpa_credential_otp`, 76,5 % en `pdpa_mykad` | no aplica | codigo propio |
| LLM frontera zero-shot | no disponible | no disponible | "probablemente superior al 83 %" segun el autor, no medido | no disponible | API de terceros |

No se dispone de datos de otros clasificadores PDPA publicados con los que comparar parametros, contexto o precision.

## Limitaciones y advertencias

- `pdpa_bank_card` (86,3 %, −1,9 puntos frente a la mayoria) y `pdpa_credential_otp` (88,2 %, 0,0 de ganancia) no funcionan: cada una tenia solo seis conversaciones de entrenamiento con la clase positiva. No deben usarse como criterio de bloqueo.
- La precision global del 83,1 % debe leerse contra una linea base de mayoria del 74,1 %: son unos nueve puntos de senal, no ochenta y tres.
- Sensibilidad a la formulacion: la misma llamada con el mismo IC, tarjeta y OTP responde "si" al 95 % en `pdpa_mykad` con turnos en ingles y "no" al 7 % con turnos en malayo.
- La severidad revierte a su prior de entrenamiento con texto no familiar: en 113 conversaciones reales en malayo sin divulgaciones, el modelo asigno severidad media o superior al 51 % mientras todas las clases binarias respondian "no". Nunca debe mostrarse la severidad sin la clase que la justifica.
- Una pagina de expresiones regulares supera al modelo en dos clases (`pdpa_email` 100 % frente a 94,1 %; `pdpa_credential_otp` 94,1 %). La ventaja del modelo en las clases de digitos es la precision frente a casi-aciertos, no la deteccion.
- Todos los datos de entrenamiento son sinteticos y ninguna llamada real ha sido etiquetada: es obligatorio validar con trafico propio antes de confiar en el modelo.
- La version anterior reportaba 100 % en `pdpa_bank_card` y `pdpa_credential_otp`, un resultado verdadero pero sin significado porque el conjunto de prueba no contenia positivos de esas clases.
- El tokenizador de este repositorio no es intercambiable con el del modelo base: usar otro `tokenizer.json` hace que las respuestas se lean de filas incorrectas.
- La variante `onnx/model_fp16.onnx` no carga.
- Licencia Apache-2.0, permisiva para uso comercial; no se documentan restricciones adicionales de uso.
- Coste por llamada: diez pasadas forward por conversacion, frente a una sola llamada de un LLM que responde las diez preguntas a la vez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/laya-pdpa-onnx-v3-32k
- Checkpoint base: https://huggingface.co/Suarify/laya-pdpa-my-v3
